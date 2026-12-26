"""Build the Super HD meshes (Windows screen version) from the upstream binary STL parts.
Usage:
 blender -b --python scripts/build_super_meshes.py -- /path/to/stls . [shard/shards] [part ...]
Then, once every shard is done:
 python scripts/build_super_meshes.py --manifest .
Same sources, same coordinates as import_bodyparts3d.py, far less reduction.
Each file models/super/<id>.chd is read by scripts/super_hd.gd.
"""
import sys, json, struct, hashlib, zlib
from pathlib import Path
SCALE=0.001075
Y_OFFSET=85.0
BUDGET={"skin":450000,"brain":250000,"cerebral_white_matter":120000,"cerebellum":130000,"heart":130000}
DEFAULT_BUDGET=70000

def manifest(root):
 standard=json.loads((root/"data/bodyparts3d_manifest.json").read_text(encoding="utf-8"))
 parts={}
 for part,record in standard["parts"].items():
  path=root/"models/super"/(part+".chd")
  if not path.exists(): continue
  raw=path.read_bytes()
  vertices,triangles=struct.unpack_from("<II",raw,4)
  parts[part]={"asset":f"models/super/{part}.chd","triangles":triangles,"vertices":vertices,"source_triangles":record["source_triangles"],"sha256_chd":hashlib.sha256(raw).hexdigest(),"sha256_stl":record["sha256_stl"]}
 out={k:standard[k] for k in ("dataset","source_repo","archive_doi","license","normalization")}
 out.update(geometry_tier="super",parts=parts)
 (root/"data/bodyparts3d_super_manifest.json").write_text(json.dumps(out,ensure_ascii=False,indent=1)+"\n",encoding="utf-8",newline="\n")
 print("SUPER_MANIFEST_OK",len(parts),"triangles",sum(p["triangles"] for p in parts.values()))

def build(source,root,shard,shards,only):
 import bpy, numpy as np
 sys.path.insert(0,str(Path(__file__).resolve().parent))
 from mesh_cut import cut
 records=json.loads((root/"data/bodyparts3d_manifest.json").read_text(encoding="utf-8"))["parts"]
 out=root/"models/super"; out.mkdir(parents=True,exist_ok=True)
 triangle=np.dtype([("n","<f4",3),("v","<f4",(3,3)),("a","<u2")])
 def blob(kind,array):
  # Header of a Godot packed array variant, then its content.
  raw=struct.pack("<II",kind,len(array))+array.tobytes()
  packed=zlib.compress(raw,9)
  return struct.pack("<II",len(raw),len(packed))+packed
 # Largest first, dealt round-robin, so that shards take similar times.
 order=sorted(records,key=lambda p:-records[p]["source_triangles"])
 for part in only or order[shard::shards]:
  record=records[part]
  total=record["source_triangles"]
  budget=BUDGET.get(part,DEFAULT_BUDGET*(2 if len(record["fma"])>1 else 1))
  if "_intercostal_" in part: budget=160000 # both sides share one source file; the other half is dropped below
  positions=[];normals=[];faces=[];base=0
  for fma in record["fma"]:
   raw=(source/(fma+".stl")).read_bytes()
   if hashlib.sha256(raw).hexdigest()!=record["sha256_stl"][fma]: raise ValueError(f"Source mismatch {part}: {fma}")
   stl=np.frombuffer(raw,triangle,offset=84)
   corners=stl["v"].reshape(-1,3)
   _,first,inverse=np.unique(np.round(corners*10000).astype(np.int64),axis=0,return_index=True,return_inverse=True)
   # Keep source order: neighbouring vertices stay close, which compresses better.
   rank=np.argsort(np.argsort(first))
   points=corners[np.sort(first)].astype(np.float64)
   tri=rank[inverse.reshape(-1)].reshape(-1,3)
   tri=tri[(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])]
   points=np.stack([points[:,0]*SCALE,(points[:,1]+Y_OFFSET)*SCALE,points[:,2]*SCALE],1)
   mesh=bpy.data.meshes.new(fma)
   mesh.vertices.add(len(points)); mesh.vertices.foreach_set("co",points.astype(np.float32).ravel())
   mesh.loops.add(tri.size); mesh.loops.foreach_set("vertex_index",tri.astype(np.int32).ravel())
   mesh.polygons.add(len(tri)); mesh.polygons.foreach_set("loop_start",np.arange(0,tri.size,3,dtype=np.int32))
   mesh.validate(); mesh.update()
   if "cut" in record: cut(mesh,*record["cut"])
   obj=bpy.data.objects.new(fma,mesh); bpy.context.collection.objects.link(obj)
   ratio=min(1.0,budget/total)
   if ratio<.98:
    modifier=obj.modifiers.new("d","DECIMATE"); modifier.ratio=ratio
   # Angle-weighted normals of the final surface.
   done=obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
   done.calc_loop_triangles()
   n=len(done.vertices)
   co=np.empty(n*3,np.float32); done.vertices.foreach_get("co",co)
   no=np.empty(n*3,np.float32); done.vertices.foreach_get("normal",no)
   ix=np.empty(len(done.loop_triangles)*3,np.int32); done.loop_triangles.foreach_get("vertices",ix)
   co=co.reshape(-1,3); no=no.reshape(-1,3); ix=ix.reshape(-1,3)
   area=np.linalg.norm(np.cross(co[ix[:,1]]-co[ix[:,0]],co[ix[:,2]]-co[ix[:,0]]),axis=1)
   ix=ix[area>2e-14]
   # Blender Z-up -> Godot Y-up; Godot draws clockwise faces, STL is counter-clockwise.
   positions.append(co[:,[0,2,1]]*[1,1,-1]); normals.append(no[:,[0,2,1]]*[1,1,-1]); faces.append(ix[:,[0,2,1]]+base)
   base+=n
   obj.to_mesh_clear(); bpy.data.objects.remove(obj); bpy.data.meshes.remove(mesh)
  positions=np.concatenate(positions); normals=np.concatenate(normals); faces=np.concatenate(faces)
  # Some sources carry a few stray specks far from the structure (e.g. FMA22349, on the
  # wrong side of the body). They are absent from the standard mesh: drop them here too.
  inside=np.all((positions>np.array(record["bounds_min"])-.003)&(positions<np.array(record["bounds_max"])+.003),axis=1)
  faces=faces[inside[faces].all(axis=1)]
  used=np.zeros(len(positions),bool); used[faces]=True
  faces=(np.cumsum(used)-1)[faces]; positions=positions[used]; normals=normals[used]
  # Rounded to 1/65536 m (15 micrometres) and 1/128: invisible, but smaller files.
  positions=(np.round(positions*65536)/65536).astype("<f4"); normals=(np.round(normals*128)/128).astype("<f4")
  data=b"CHD1"+struct.pack("<II",len(positions),len(faces))+blob(36,positions)+blob(36,normals)+blob(30,faces.astype("<i4").reshape(-1))
  (out/(part+".chd")).write_bytes(data)
  low,high=positions.min(0),positions.max(0)
  drift=max(np.abs(low-record["bounds_min"]).max(),np.abs(high-record["bounds_max"]).max())
  print("SUPER",part,total,"->",len(faces),"bytes",len(data),"drift_mm",round(float(drift)*1000,2),flush=True)

if __name__=="__main__":
 if sys.argv[1:2]==["--manifest"]: manifest(Path(sys.argv[2]).resolve())
 else:
  args=sys.argv[sys.argv.index("--")+1:]
  k,n=(int(x) for x in args[2].split("/")) if len(args)>2 else (0,1)
  build(Path(args[0]).resolve(),Path(args[1]).resolve(),k,n,args[3:])
