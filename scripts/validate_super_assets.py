"""Check every Super HD mesh: integrity, indices, normals, source and position."""
import hashlib,json,struct,sys,zlib
from array import array
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def load(name): return json.loads((ROOT/"data"/name).read_text(encoding="utf-8"))["parts"]
def check(job):
 part,rec,ref=job
 raw=(ROOT/rec["asset"]).read_bytes()
 assert raw[:4]==b"CHD1" and hashlib.sha256(raw).hexdigest()==rec["sha256_chd"],part
 vertices,triangles=struct.unpack_from("<II",raw,4)
 assert (vertices,triangles)==(rec["vertices"],rec["triangles"]) and triangles<=rec["source_triangles"],part
 assert rec["sha256_stl"]==ref["sha256_stl"],part
 at=12;blobs=[]
 for kind,count,code,width in ((36,vertices,"f",3),(36,vertices,"f",3),(30,triangles*3,"i",1)):
  size,packed=struct.unpack_from("<II",raw,at);at+=8
  data=zlib.decompress(raw[at:at+packed]);at+=packed
  assert len(data)==size and struct.unpack_from("<II",data)==(kind,count) and size==8+count*width*4,part
  values=array(code);values.frombytes(data[8:]);blobs.append(values)
 assert at==len(raw),part
 co,no,ix=blobs
 assert min(ix)>=0 and max(ix)<vertices,part
 drift=0
 for k in range(3):
  drift=max(drift,abs(min(co[k::3])-ref["bounds_min"][k]),abs(max(co[k::3])-ref["bounds_max"][k]))
 assert drift<.01,(part,drift)
 # Faces must agree with normals (Godot draws clockwise faces).
 agree=total=0
 for t in range(0,len(ix),3*max(1,triangles//400)):
  a,b,c=(co[3*i:3*i+3] for i in ix[t:t+3]);n=no[3*ix[t]:3*ix[t]+3]
  u=[b[k]-a[k] for k in range(3)];v=[c[k]-a[k] for k in range(3)]
  agree+=(v[1]*u[2]-v[2]*u[1])*n[0]+(v[2]*u[0]-v[0]*u[2])*n[1]+(v[0]*u[1]-v[1]*u[0])*n[2]>0;total+=1
 assert agree>.9*total,(part,"faces",agree,total)
 return triangles
def check_female(job):
 part,rec,male,ref=job
 raw=(ROOT/rec["asset"]).read_bytes();faces=(ROOT/rec["faces"]).read_bytes()
 assert raw[:4]==b"CHF1" and hashlib.sha256(raw).hexdigest()==rec["sha256_chf"],part
 # Vertex order is shared with the male file: rebuild both or neither.
 assert rec["faces"]==male["asset"] and rec["faces_sha256"]==hashlib.sha256(faces).hexdigest(),(part,"build_super_female.py à relancer")
 vertices=struct.unpack_from("<I",raw,4)[0]
 assert vertices==rec["vertices"]==male["vertices"] and rec["triangles"]==male["triangles"],part
 at=8;blobs=[]
 for _ in range(2):
  size,packed=struct.unpack_from("<II",raw,at);at+=8
  data=zlib.decompress(raw[at:at+packed]);at+=packed
  assert len(data)==size==8+vertices*12 and struct.unpack_from("<II",data)==(36,vertices),part
  values=array("f");values.frombytes(data[8:]);blobs.append(values)
 assert at==len(raw),part
 co,no=blobs
 for k in range(3): assert max(abs(min(co[k::3])-ref["bounds_min"][k]),abs(max(co[k::3])-ref["bounds_max"][k]))<.004,(part,"position")
 # A few vertices belong to no drawn face and have no normal (0.02 % of the male ones).
 sample=[.9<sum(x*x for x in no[i:i+3])<1.1 for i in range(0,len(no),3*max(1,vertices//400))]
 assert sum(sample)>=.97*len(sample),(part,"normals")
 return rec["triangles"]
if __name__=="__main__":
 H,M=load("bodyparts3d_super_manifest.json"),load("bodyparts3d_manifest.json")
 assert set(H)<=set(M)
 with ProcessPoolExecutor() as pool: counts=list(pool.map(check,[(k,H[k],M[k]) for k in H],chunksize=8))
 print("SUPER_OK",len(counts),sum(counts))
 F,R=load("female_super_manifest.json"),load("female_manifest.json")
 assert set(F)=={k for k,r in R.items() if r["origin"]=="adapted"}|{"skin"}
 with ProcessPoolExecutor() as pool: counts=list(pool.map(check_female,[(k,F[k],H[k],R[k]) for k in F if k!="skin"],chunksize=8))
 # The female skin has its own faces and no male counterpart; its STL and budget do not apply.
 counts.append(check(("skin",{**F["skin"],"source_triangles":500000,"sha256_stl":0},{**R["skin"],"sha256_stl":0})))
 print("SUPER_FEMALE_OK",len(counts),sum(counts))
