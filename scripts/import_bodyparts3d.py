"""Build the licensed male atlas subset from upstream binary STL parts.
Usage:
 blender -b --python scripts/import_bodyparts3d.py -- /path/to/validated/stls .
Reads data/bodyparts3d_mapping.json; each input file FMA*.stl is individually
identified in the pinned BodyParts3D mirror. See models/LICENSE_BODY_PARTS_3D.txt.
"""
import bpy, sys, json, struct, hashlib, math
from pathlib import Path
from array import array
args=sys.argv[sys.argv.index("--")+1:]
source=Path(args[0]); root=Path(args[1]).resolve(); mapping=json.loads((root/"data/bodyparts3d_mapping.json").read_text())
destination=root/"models/male";destination.mkdir(parents=True,exist_ok=True)
manifest={}
if "--only-new" in args[2:]:
 previous=json.loads((root/"data/bodyparts3d_manifest.json").read_text())
 # Preserve validated exports byte-for-byte; never skip a changed mapping.
 for part,record in previous["parts"].items():
  if mapping.get(part)==record["fma"] and (root/record["asset"]).exists():
   manifest[part]=record
# One uniform body-space transform, no individual repositioning:
# (source X,Y,Z mm) -> Godot (X, Z, -Y) in normalized scene metres.
# Blend coordinates are Z-up; glTF export performs Y-up conversion.
SCALE=0.001075
Y_OFFSET=85.0
def read_stl(path):
 b=path.read_bytes()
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

for part,ids in mapping.items():
 if part in manifest: continue
 bpy.ops.object.select_all(action="SELECT");bpy.ops.object.delete(use_global=False)
 total_input=0; hashes={};all_objects=[]
 for fma in ids:
  raw=source/(fma+".stl")
  verts,faces,n,sha=read_stl(raw);total_input+=n;hashes[fma]=sha
  mesh=bpy.data.meshes.new(fma);mesh.from_pydata(verts,[],faces);mesh.validate();mesh.update()
  obj=bpy.data.objects.new(fma,mesh);bpy.context.collection.objects.link(obj)
  # preserve fine shapes, target a practical mesh budget for mobile.
  if part.startswith(("carp_","tars_","meta_","ph_")): goal=1200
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
 for obj in all_objects:obj.select_set(True)
 bpy.context.view_layer.objects.active=all_objects[0]
 if len(all_objects)>1:bpy.ops.object.join()
 obj=bpy.context.view_layer.objects.active
 obj.name=part
 triangles=sum(len(p.vertices)-2 for p in obj.data.polygons)
 coords=[v.co for v in obj.data.vertices]
 bmin=[min(v.x for v in coords),min(v.z for v in coords),-max(v.y for v in coords)]
 bmax=[max(v.x for v in coords),max(v.z for v in coords),-min(v.y for v in coords)]
 out=destination/(part+".glb")
 bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", use_selection=True, export_yup=True, export_materials="NONE", export_normals=True)
 manifest[part]={"fma":ids,"source_triangles":total_input,"triangles":triangles,"sha256_stl":hashes,"bounds_min":bmin,"bounds_max":bmax,"asset":f"models/male/{part}.glb"}
 print("ATLAS_ASSET",part,triangles,flush=True)
 for mesh in list(bpy.data.meshes):
  if mesh.users==0:bpy.data.meshes.remove(mesh)
(root/"data/bodyparts3d_manifest.json").write_text(json.dumps({"dataset":"BodyParts3D 3.0 / 20110915 (male adult)","source_repo":"https://github.com/Kevin-Mattheus-Moerman/BodyParts3D/tree/2c83c698788cff57f6317bddcf712e7acfbea7d8/assets/BodyParts3D_data/stl","archive_doi":"https://doi.org/10.18908/lsdba.nbdc00837-000","license":"CC BY-SA 2.1 Japan (mirror-derived meshes)","normalization":{"scale_from_mm":SCALE,"y_source_offset_mm":Y_OFFSET,"axes":"X, Z, -Y; uniform scale to schematic body stage"},"parts":manifest},ensure_ascii=False,indent=2)+"\n")
print("ATLAS_EXPORT_OK",len(manifest),sum(x["triangles"] for x in manifest.values()),flush=True)
