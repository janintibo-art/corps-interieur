"""Validate the independently generated higher-detail GLBs against their standard source."""
import json,math
from validate_v10_assets import ROOT,M,validate_glb
H=json.loads((ROOT/'data/bodyparts3d_hd_manifest.json').read_text())['parts']
P=json.loads((ROOT/'data/bodyparts3d_hd_plan.json').read_text())
assert len(H)==22 and set(H)==set(P)
total=0
for id,rec in H.items():
    ref=M[id]
    assert ref['fma']==rec['fma'] and ref['sha256_stl']==rec['sha256_stl'] and ref['source_triangles']==rec['source_triangles'],id
    assert rec['asset']==f"models/hd/{id}.glb"
    count,degenerate,digest=validate_glb(ROOT/rec['asset'])
    assert count==rec['triangles'] and digest==rec['sha256_glb'] and degenerate==0,(id,count,degenerate)
    assert count>ref['triangles'] and count<=rec['source_triangles'],id
    for axis in ['bounds_min','bounds_max']:
        delta=math.dist(rec[axis],ref[axis])
        assert delta<.01,(id,axis,delta)
    total+=count
    print(id,ref['triangles'],'->',count,'triangles')
print('HD_GLB_OK',len(H),total)
