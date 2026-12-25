"""Structural and provenance checks of V18 GLBs (stdlib only)."""
import json
from validate_v10_assets import ROOT, M, validate_glb
V=json.loads((ROOT/'data/bodyparts3d_v18_sources.json').read_text())
if __name__=='__main__':
    total=0; degenerates=0
    assert len(V['structures'])==50 and len(V['files'])==49
    assert set(V['zones'])==set(V['structures'])
    for id,ids in V['structures'].items():
        r=M[id]; assert r['fma']==ids
        assert all(r['sha256_stl'][i]==V['files'][i]['sha256'] for i in ids)
        assert r.get('half')==V['half'].get(id)
        if r.get('half'): assert (r['bounds_max'][0]<.012) if r['half']=='droit' else (r['bounds_min'][0]>-.012),id
        count,degenerate,digest=validate_glb(ROOT/r['asset'])
        assert count==r['triangles'],(id,count,r['triangles'])
        assert digest==r['sha256_glb']
        total+=count;degenerates+=degenerate
        print(f'{id}: {count} triangles; {degenerate} de surface nulle')
    print(f'V18_GLB_OK {len(V["structures"])} maillages, {total} triangles, {degenerates} triangles de surface nulle')
    assert degenerates==0
