"""Carry the dense Super HD male meshes to the female proportions.
Usage:
 blender -b --python scripts/build_super_female.py -- . [shard/shards] [part ...]
Then: python scripts/build_super_female.py --manifest .
models/female/<id>.glb keeps the vertices of models/male/<id>.glb in the same order
(build_female.py), so their difference is the displacement chosen for that part. Each
dense vertex takes the displacement of the closest point of the standard male surface.
Nothing new is claimed anatomically: same faces as the male, adapted proportions.
models/super_female/<id>.chf holds positions and normals; faces stay in the male .chd.
"""
import sys, json, struct, hashlib, zlib
from pathlib import Path

def records(root,name): return json.loads((root/"data"/name).read_text(encoding="utf-8"))

def manifest(root):
 male=records(root,"bodyparts3d_super_manifest.json")["parts"]
 parts={}
 for part,record in records(root,"female_manifest.json")["parts"].items():
  path=root/"models/super_female"/(part+".chf")
  if record["origin"]!="adapted" or not path.exists(): continue
  raw=path.read_bytes()
  parts[part]={"asset":f"models/super_female/{part}.chf","faces":male[part]["asset"],"faces_sha256":male[part]["sha256_chd"],"triangles":male[part]["triangles"],"vertices":struct.unpack_from("<I",raw,4)[0],"sha256_chf":hashlib.sha256(raw).hexdigest()}
 # The skin is a mesh of its own (build_female_skin.py), so it carries its faces too.
 raw=(root/"models/super_female/skin.chd").read_bytes(); vertices,triangles=struct.unpack_from("<II",raw,4)
 parts["skin"]={"asset":"models/super_female/skin.chd","triangles":triangles,"vertices":vertices,"sha256_chd":hashlib.sha256(raw).hexdigest()}
 out={"adapted":records(root,"female_manifest.json")["adapted"],"geometry_tier":"super","parts":parts}
 (root/"data/female_super_manifest.json").write_text(json.dumps(out,ensure_ascii=False,indent=1)+"\n",encoding="utf-8",newline="\n")
 print("SUPER_FEMALE_MANIFEST_OK",len(parts),"triangles",sum(p["triangles"] for p in parts.values()))

def build(root,shard,shards,only):
 import numpy as np
 from mathutils.bvhtree import BVHTree
 male=records(root,"bodyparts3d_super_manifest.json")["parts"]
 standard=records(root,"bodyparts3d_manifest.json")["parts"]
 female={k:r for k,r in records(root,"female_manifest.json")["parts"].items() if r["origin"]=="adapted"}
 out=root/"models/super_female"; out.mkdir(parents=True,exist_ok=True)
 def glb(path):
  raw=path.read_bytes(); size=struct.unpack_from("<I",raw,12)[0]
  doc=json.loads(raw[20:20+size]); data=raw[28+size:]
  points=[];faces=[];base=0
  def read(index):
   a=doc["accessors"][index]; v=doc["bufferViews"][a["bufferView"]]
   width={"SCALAR":1,"VEC3":3}[a["type"]]; kind={5126:"<f4",5123:"<u2",5125:"<u4"}[a["componentType"]]
   return np.frombuffer(data,kind,a["count"]*width,v.get("byteOffset",0)+a.get("byteOffset",0)).reshape(-1,width)
  for mesh in doc["meshes"]:
   for prim in mesh["primitives"]:
    p=read(prim["attributes"]["POSITION"]); points.append(p); faces.append(read(prim["indices"]).reshape(-1,3).astype(np.int64)+base); base+=len(p)
  return np.concatenate(points).astype(np.float64),np.concatenate(faces)
 def blob(array):
  raw=struct.pack("<II",36,len(array))+array.astype("<f4").tobytes(); packed=zlib.compress(raw,9)
  return struct.pack("<II",len(raw),len(packed))+packed
 order=sorted(female,key=lambda k:-male[k]["vertices"])
 for part in only or order[shard::shards]:
  raw=(root/male[part]["asset"]).read_bytes(); at=12; arrays=[]
  for kind in ("<f4","<f4","<i4"):
   size,packed=struct.unpack_from("<II",raw,at)
   arrays.append(np.frombuffer(zlib.decompress(raw[at+8:at+8+packed]),kind,offset=8)); at+=8+packed
  dense=arrays[0].reshape(-1,3).astype(np.float64); faces=arrays[2].reshape(-1,3)
  a,tri=glb(root/standard[part]["asset"]); b,tri2=glb(root/female[part]["asset"])
  if a.shape!=b.shape or not np.array_equal(tri,tri2): raise ValueError(f"{part}: male and female differ in topology")
  move=b-a
  tree=BVHTree.FromPolygons(a.tolist(),tri.tolist(),all_triangles=True)
  hit=np.empty(len(dense),np.int64); near=np.empty((len(dense),3))
  for i,p in enumerate(dense.tolist()):
   q,_,hit[i],_=tree.find_nearest(p); near[i]=q
  # Barycentric mix of the three corner displacements.
  t=tri[hit]; e0=a[t[:,1]]-a[t[:,0]]; e1=a[t[:,2]]-a[t[:,0]]; e=near-a[t[:,0]]
  d00=(e0*e0).sum(1); d01=(e0*e1).sum(1); d11=(e1*e1).sum(1); d20=(e*e0).sum(1); d21=(e*e1).sum(1)
  den=d00*d11-d01*d01; flat=den<1e-30; den[flat]=1
  v=np.where(flat,0,(d11*d20-d01*d21)/den).clip(0,1); w=np.where(flat,0,(d00*d21-d01*d20)/den).clip(0,1)
  shift=move[t[:,0]]*np.clip(1-v-w,0,1)[:,None]+move[t[:,1]]*v[:,None]+move[t[:,2]]*w[:,None]
  # The piecewise linear field creases along coarse edges: average it over neighbours.
  edges=np.concatenate([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]]); n=len(dense)
  start=np.concatenate([edges[:,0],edges[:,1]]); end=np.concatenate([edges[:,1],edges[:,0]])
  degree=np.maximum(np.bincount(start,minlength=n),1)
  for _ in range(20):
   mean=np.stack([np.bincount(start,shift[end,k],n) for k in range(3)],1)/degree[:,None]
   shift=.4*shift+.6*mean
  new=np.round((dense+shift)*65536)/65536
  # Clockwise faces, as Godot draws them.
  cross=np.cross(new[faces[:,2]]-new[faces[:,0]],new[faces[:,1]]-new[faces[:,0]])
  normal=np.stack([sum(np.bincount(faces[:,c],cross[:,k],n) for c in range(3)) for k in range(3)],1)
  length=np.linalg.norm(normal,axis=1,keepdims=True); old=arrays[1].reshape(-1,3)
  normal=np.where(length>0,normal/np.where(length>0,length,1),old); normal=np.round(normal*128)/128
  (out/(part+".chf")).write_bytes(b"CHF1"+struct.pack("<I",n)+blob(new)+blob(normal))
  drift=max(np.abs(new.min(0)-female[part]["bounds_min"]).max(),np.abs(new.max(0)-female[part]["bounds_max"]).max())
  print("FEMALE",part,n,"move_mm",round(float(np.linalg.norm(shift,axis=1).mean()*1000),1),"drift_mm",round(float(drift)*1000,2),flush=True)

if __name__=="__main__":
 if sys.argv[1:2]==["--manifest"]: manifest(Path(sys.argv[2]).resolve())
 else:
  args=sys.argv[sys.argv.index("--")+1:]
  k,n=(int(x) for x in args[1].split("/")) if len(args)>1 else (0,1)
  build(Path(args[0]).resolve(),k,n,args[2:])
