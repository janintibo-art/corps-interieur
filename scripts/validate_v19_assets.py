"""Structural and provenance checks of V19 GLBs (stdlib only)."""
import json
from validate_v10_assets import ROOT, M, validate_glb
V=json.loads((ROOT/'data/bodyparts3d_v19_sources.json').read_text())
if __name__=='__main__':
    total=0; degenerates=0
    assert len(V['structures'])==21 and len(V['files'])==20
    assert set(V['zones'])==set(V['structures'])
    for id,ids in V['structures'].items():
        r=M[id]; assert r['fma']==ids
        assert all(r['sha256_stl'][i]==V['files'][i]['sha256'] for i in ids)
        assert r.get('cut')==V['cut'].get(id)
        assert r.get('half')==V['half'].get(id)
        if r.get('half'): assert (r['bounds_max'][0]<.012) if r['half']=='droit' else (r['bounds_min'][0]>-.012),id
        count,degenerate,digest=validate_glb(ROOT/r['asset'])
        assert count==r['triangles'],(id,count,r['triangles'])
        assert digest==r['sha256_glb']
        total+=count;degenerates+=degenerate
        print(f'{id}: {count} triangles; {degenerate} de surface nulle')
    low,high=M['sacrum']['bounds_min'][1],M['coccyx']['bounds_max'][1]
    assert M['sacrum']['cut']==V['cut']['sacrum'] and abs(low-high)<.002,'sacrum et coccyx se touchent'
    print(f'V19_GLB_OK {len(V["structures"])} maillages, {total} triangles, {degenerates} triangles de surface nulle')
    assert degenerates==0
