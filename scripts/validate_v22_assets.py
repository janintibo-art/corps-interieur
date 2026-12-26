"""Structural, provenance and position checks of V22 GLBs (stdlib only)."""
import json
from validate_v10_assets import ROOT, M, validate_glb
V=json.loads((ROOT/'data/bodyparts3d_v22_sources.json').read_text())
low=lambda id,k: M[id]['bounds_min'][k]
high=lambda id,k: M[id]['bounds_max'][k]
if __name__=='__main__':
    total=0; degenerates=0
    assert len(V['structures'])==5 and set(V['zones'])==set(V['structures'])
    for id,ids in V['structures'].items():
        r=M[id]; assert r['fma']==ids
        assert all(r['sha256_stl'][i]==V['files'][i]['sha256'] for i in ids)
        count,degenerate,digest=validate_glb(ROOT/r['asset'])
        assert count==r['triangles'] and digest==r['sha256_glb'],id
        assert not (ROOT/f'models/female/{id}.glb').exists(),'pièce masculine absente du corps féminin'
        total+=count;degenerates+=degenerate
    for side,sign in (('droit',-1),('gauche',1)):
        for id in (f'epididymis_{side}',f'seminal_vesicle_{side}'): assert sign*(low(id,0)+high(id,0))>0,id
        assert low(f'epididymis_{side}',2)<low(f'testis_{side}',2),'épididyme en arrière du testicule'
        assert high(f'seminal_vesicle_{side}',2)<high('bladder',2) and high(f'seminal_vesicle_{side}',1)>high('prostate',1),'vésicule derrière la vessie, au-dessus de la prostate'
    assert high('urethra_male',1)>high('prostate',1) and low('urethra_male',1)<low('prostate',1),"l'urètre traverse la prostate"
    print(f'V22_GLB_OK {len(V["structures"])} maillages, {total} triangles, {degenerates} triangles de surface nulle')
    assert degenerates==0
