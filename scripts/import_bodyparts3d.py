"""Build the licensed male atlas subset from upstream binary STL parts.
Usage:
 blender -b --python scripts/import_bodyparts3d.py -- /path/to/validated/stls .
Reads data/bodyparts3d_mapping.json; each input file FMA*.stl is individually
identified in the pinned BodyParts3D mirror. See models/LICENSE_BODY_PARTS_3D.txt.
"""
import bpy, bmesh, sys, json, struct, hashlib, math
from pathlib import Path
from array import array
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mesh_cut import cut
args=sys.argv[sys.argv.index("--")+1:]
source=Path(args[0]); root=Path(args[1]).resolve()
hd="--hd" in args[2:]
base_manifest=json.loads((root/"data/bodyparts3d_manifest.json").read_text()) if hd else {}
hd_plan=json.loads((root/"data/bodyparts3d_hd_plan.json").read_text()) if hd else {}
mapping={part:base_manifest["parts"][part]["fma"] for part in hd_plan} if hd else json.loads((root/"data/bodyparts3d_mapping.json").read_text())
destination=root/("models/hd" if hd else "models/male");destination.mkdir(parents=True,exist_ok=True)
manifest_file=root/("data/bodyparts3d_hd_manifest.json" if hd else "data/bodyparts3d_manifest.json")
manifest={}
verified_sources={}
verified_zones={}
cuts={} # parts taken from one side of a plane: see mesh_cut.py
halves={} # parts kept on one side only: source files that join both sides, or stray islands
for receipt in sorted((root/"data").glob("bodyparts3d_v*_sources.json")):
 data=json.loads(receipt.read_text())
 verified_sources.update(data["files"])
 verified_zones.update(data.get("zones",{}))
 halves.update(data.get("half",{}))
 cuts.update(data.get("cut",{}))
if "--only-new" in args[2:] and manifest_file.exists():
 previous=json.loads(manifest_file.read_text())
 for part,record in previous["parts"].items():
  if mapping.get(part)==record["fma"] and record.get("cut")==cuts.get(part) and (root/record["asset"]).exists():
   manifest[part]=record
# One uniform body-space transform, no individual repositioning:
# (source X,Y,Z mm) -> Godot (X, Z, -Y) in normalized scene metres.
# Blend coordinates are Z-up; glTF export performs Y-up conversion.
SCALE=0.001075
Y_OFFSET=85.0
def read_stl(path):
 b=path.read_bytes()
 if path.stem in verified_sources:
  expected=verified_sources[path.stem]
  actual_git=hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
  if len(b)!=expected["size_bytes"] or actual_git!=expected["git_blob_sha1"] or hashlib.sha256(b).hexdigest()!=expected["sha256"]:
   raise ValueError(f"Source mismatch: {path}")
 if len(b)<84: raise ValueError(f"Bad STL {path}")
 n=struct.unpack_from("<I",b,80)[0]
 if len(b)!=84+n*50: raise ValueError(f"STL length mismatch {path}")
 verts=[];faces=[];dedup={}
 for offset in range(84,len(b),50):
  coords=struct.unpack_from("<9f",b,offset+12)
  ids=[]
  for k in range(0,9,3):
   x,y,z=coords[k:k+3]
   if not all(math.isfinite(f) for f in (x,y,z)): raise ValueError(str(path))
   # weld exact source duplicates, preserving triangle topology.
   v=(round(x,4),round(y,4),round(z,4))
   if v not in dedup:
    dedup[v]=len(verts)
    verts.append((x*SCALE,(y+Y_OFFSET)*SCALE,z*SCALE))
   ids.append(dedup[v])
  if len(set(ids))==3:faces.append(tuple(ids))
 return verts,faces,n,hashlib.sha256(b).hexdigest()


def keep_half(verts,faces,side):
 """Keep the connected islands lying on one side of the median plane (right: x<0)."""
 parent=list(range(len(verts)))
 def root(i):
  while parent[i]!=i: parent[i]=parent[parent[i]];i=parent[i]
  return i
 for a,b,c in faces: parent[root(b)]=root(a);parent[root(c)]=root(a)
 total={}
 for i,v in enumerate(verts):
  t=total.setdefault(root(i),[0.0,0]);t[0]+=v[0];t[1]+=1
 kept=[f for f in faces if (total[root(f[0])][0]<0)==(side=="droit")]
 order={i:n for n,i in enumerate(sorted({i for f in kept for i in f}))}
 return [verts[i] for i in order],[tuple(order[i] for i in f) for f in kept]

def glb_summary(path):
 raw=path.read_bytes()
 magic,version,length=struct.unpack_from("<4sII",raw,0)
 if magic!=b"glTF" or version!=2 or length!=len(raw): raise ValueError(f"Bad GLB: {path}")
 n,kind=struct.unpack_from("<I4s",raw,12)
 if kind!=b"JSON": raise ValueError(f"Bad GLB JSON: {path}")
 doc=json.loads(raw[20:20+n])
 count=0; positions=[]
 for mesh in doc["meshes"]:
  for primitive in mesh["primitives"]:
   if primitive.get("mode",4)!=4: raise ValueError(f"Nontriangle primitive: {path}")
   count+=doc["accessors"][primitive["indices"]]["count"]//3
   positions.append(doc["accessors"][primitive["attributes"]["POSITION"]])
 return count,[min(a["min"][k] for a in positions) for k in range(3)],[max(a["max"][k] for a in positions) for k in range(3)],hashlib.sha256(raw).hexdigest()

for part,ids in mapping.items():
 if part in manifest: continue
 bpy.ops.object.select_all(action="SELECT");bpy.ops.object.delete(use_global=False)
 total_input=0; hashes={};all_objects=[]
 for fma in ids:
  raw=source/(fma+".stl")
  verts,faces,n,sha=read_stl(raw);total_input+=n;hashes[fma]=sha
  if hd and sha!=base_manifest["parts"][part]["sha256_stl"][fma]: raise ValueError(f"HD source mismatch {part}: {fma}")
  if part in halves: verts,faces=keep_half(verts,faces,halves[part])
  mesh=bpy.data.meshes.new(fma);mesh.from_pydata(verts,[],faces);mesh.validate();mesh.update()
  if part in cuts: cut(mesh,*cuts[part])
  obj=bpy.data.objects.new(fma,mesh);bpy.context.collection.objects.link(obj)
  # preserve fine shapes, target a practical mesh budget for mobile.
  if hd: goal=int(hd_plan[part])
  elif part=="skin": goal=32000
  elif part.endswith(("_intercostal_droit","_intercostal_gauche")): goal=8960
  elif part=="muscle_diaphragm": goal=9000
  elif verified_zones.get(part)=="disc": goal=900
  elif verified_zones.get(part)=="pelvic_floor": goal=3000
  elif verified_zones.get(part)=="ligament": goal=2000
  elif verified_zones.get(part)=="cartilage": goal=2200 if "8_10" in part else 900
  elif part=="brain": goal=max(700,int(n*.055))
  elif part=="cerebellum": goal=16000
  elif part=="cerebral_white_matter": goal=14000
  elif verified_zones.get(part)=="cortex": goal=3000//len(ids)
  elif part=="heart": goal=10000
  elif part.startswith(("deltoid_","biceps_","triceps_","pectoralis_","rectus_","quadriceps_","hamstrings_","gastrocnemius_","latissimus_","gluteus_")): goal=3200 if len(ids)>1 else 4200
  elif verified_zones.get(part) in ("face","jaw"): goal=3000 if verified_zones[part]=="face" else 4000
  elif verified_zones.get(part) in ("back","abdomen","chest","neck"): goal=6000 if verified_zones.get(part) in ("back","abdomen") else 4000
  elif part.startswith("muscle_"): goal=2000 if verified_zones.get(part) in ("hand","foot") else 3000 if len(ids)==1 else 2600
  elif part.startswith("tooth_"): goal=1400
  elif part.startswith(("carp_","tars_","meta_","ph_")): goal=1200
  elif part in ("lung_droit","lung_gauche","small_intestine","colon"): goal=4800
  elif part in ("bronchi","pulmonary_arteries","pulmonary_veins"): goal=11000
  elif part in ("midbrain","pons","medulla","pancreas","thymus"): goal=5000
  elif part.startswith("rib_"): goal=1400
  elif part[0] in "ctl" and part[1:].isdigit(): goal=1800
  elif part in ("frontal","occipital","sacrum","mandible","liver","stomach"): goal=3500
  else: goal=2600
  bpy.context.view_layer.objects.active=obj;obj.select_set(True)
  if len(mesh.polygons)>goal:
   dec=obj.modifiers.new("Mobile decimation","DECIMATE")
   dec.ratio=goal/len(mesh.polygons)
   bpy.ops.object.modifier_apply(modifier=dec.name)
  for poly in obj.data.polygons:poly.use_smooth=True
  obj.select_set(False);all_objects.append(obj)
  del verts,faces
 for obj in all_objects:obj.select_set(True)
 bpy.context.view_layer.objects.active=all_objects[0]
 if len(all_objects)>1:bpy.ops.object.join()
 obj=bpy.context.view_layer.objects.active
 obj.name=part
 obj.data.validate(verbose=False, clean_customdata=True)
 # Remove numerically collapsed triangles after reduction (negligible area in metres).
 bm=bmesh.new();bm.from_mesh(obj.data)
 collapsed=[f for f in bm.faces if f.calc_area()<=(1e-11 if part in halves else 1e-14)]
 if collapsed:
  bmesh.ops.delete(bm,geom=collapsed,context="FACES")
  bm.to_mesh(obj.data)
 bm.free()
 obj.data.update()
 triangles=sum(len(p.vertices)-2 for p in obj.data.polygons)
 coords=[v.co for v in obj.data.vertices]
 bmin=[min(v.x for v in coords),min(v.z for v in coords),-max(v.y for v in coords)]
 bmax=[max(v.x for v in coords),max(v.z for v in coords),-min(v.y for v in coords)]
 out=destination/(part+".glb")
 bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", use_selection=True, export_yup=True, export_materials="NONE", export_normals=True)
 actual_triangles,bmin,bmax,glb_sha=glb_summary(out)
 manifest[part]={"fma":ids,**({"half":halves[part]} if part in halves else {}),**({"cut":cuts[part]} if part in cuts else {}),"source_triangles":total_input,"pre_export_triangles":triangles,"triangles":actual_triangles,"sha256_stl":hashes,"sha256_glb":glb_sha,"bounds_min":bmin,"bounds_max":bmax,"asset":str(out.relative_to(root))}
 triangles=actual_triangles
 print("ATLAS_ASSET",part,triangles,flush=True)
 for mesh in list(bpy.data.meshes):
  if mesh.users==0:bpy.data.meshes.remove(mesh)
manifest_file.write_text(json.dumps({"dataset":"BodyParts3D 3.0 / 20110915 (male adult)","source_repo":"https://github.com/Kevin-Mattheus-Moerman/BodyParts3D/tree/2c83c698788cff57f6317bddcf712e7acfbea7d8/assets/BodyParts3D_data/stl","archive_doi":"https://doi.org/10.18908/lsdba.nbdc00837-000","license":"CC BY-SA 2.1 Japan (mirror-derived meshes)","normalization":{"scale_from_mm":SCALE,"y_source_offset_mm":Y_OFFSET,"axes":"X, Z, -Y; uniform scale to schematic body stage"},"parts":manifest,"geometry_tier":"high" if hd else "standard"},ensure_ascii=False,indent=2)+"\n")
print("ATLAS_EXPORT_OK",len(manifest),sum(x["triangles"] for x in manifest.values()),flush=True)
