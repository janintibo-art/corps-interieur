"""Structural verification of V10's GLB payloads (no extra dependencies)."""
import math
import hashlib
import json
import struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
M=json.loads((ROOT/'data/bodyparts3d_manifest.json').read_text())['parts']
V=json.loads((ROOT/'data/bodyparts3d_v10_sources.json').read_text())
def accessor(data, doc, i):
    a=doc['accessors'][i]; v=doc['bufferViews'][a['bufferView']]
    fmt={5121:'B',5123:'H',5125:'I',5126:'f'}[a['componentType']]
    n={'SCALAR':1,'VEC3':3}[a['type']]
    st=struct.Struct('<'+fmt*n)
    start=v.get('byteOffset',0)+a.get('byteOffset',0)
    stride=v.get('byteStride',st.size)
    assert start+(a['count']-1)*stride+st.size<=len(data)
    return [st.unpack_from(data,start+j*stride) for j in range(a['count'])]
def validate_glb(path):
    raw=path.read_bytes()
    magic,version,length=struct.unpack_from('<4sII',raw,0)
    assert magic==b'glTF' and version==2 and length==len(raw),path
    n,kind=struct.unpack_from('<I4s',raw,12)
    assert kind==b'JSON'
    doc=json.loads(raw[20:20+n])
    start=20+n
    nbin,kind=struct.unpack_from('<I4s',raw,start)
    assert kind==b'BIN\0' and start+8+nbin==len(raw)
    data=raw[start+8:]
    count=0; problematic=0
    for mesh in doc['meshes']:
        for p in mesh['primitives']:
            assert p.get('mode',4)==4
            xyz=accessor(data,doc,p['attributes']['POSITION'])
            assert xyz and all(math.isfinite(x) for v in xyz for x in v)
            if 'NORMAL' in p['attributes']:
                normals=accessor(data,doc,p['attributes']['NORMAL'])
                assert len(normals)==len(xyz) and all(math.isfinite(x) for v in normals for x in v)
            indexes=[v[0] for v in accessor(data,doc,p['indices'])]
            assert len(indexes)%3==0 and min(indexes)>=0 and max(indexes)<len(xyz)
            for i in range(0,len(indexes),3):
                a,b,c=(xyz[j] for j in indexes[i:i+3])
                u=[b[k]-a[k] for k in range(3)]; w=[c[k]-a[k] for k in range(3)]
                x=u[1]*w[2]-u[2]*w[1];y=u[2]*w[0]-u[0]*w[2];z=u[0]*w[1]-u[1]*w[0]
                if x*x+y*y+z*z==0: problematic+=1
            count+=len(indexes)//3
    return count,problematic,hashlib.sha256(raw).hexdigest()
if __name__=='__main__':
    total=0; degenerates=0
    for id,ids in V['structures'].items():
        r=M[id]; assert r['fma']==ids
        assert all(r['sha256_stl'][i]==V['files'][i]['sha256'] for i in ids)
        count,degenerate,digest=validate_glb(ROOT/r['asset'])
        assert count==r['triangles'],(id,count,r['triangles'])
        assert digest==r['sha256_glb']
        total+=count;degenerates+=degenerate
        print(f'{id}: {count} triangles; {degenerate} de surface nulle')
    print(f'V10_GLB_OK {len(V["structures"])} maillages, {total} triangles, {degenerates} triangles de surface nulle')
    assert degenerates==0
