"""Structural, provenance and placement checks of the V23 ducts and prostate zones (stdlib only)."""
import json
from validate_v10_assets import ROOT, M, validate_glb
ZONES=['prostate_peripheral_zone','prostate_central_zone','prostate_transition_zone']
if __name__=='__main__':
    R=json.loads((ROOT/'data/hubmap_male_manifest.json').read_text())['parts']; total=0
    ids=ZONES+[f'{k}_{s}' for k in ('vas_deferens','ejaculatory_duct') for s in ('droit','gauche')]
    for id in ids:
        r=R[id]; assert r['origin']=='native' and all(n.startswith('VH_M_') for n in r['source_nodes'])
        triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(id,degenerate); total+=triangles
        assert not (ROOT/f'models/female/{id}.glb').exists(),id
    p=M['prostate']
    for id in ZONES: assert all(R[id]['bounds_min'][k]>p['bounds_min'][k]-.001 and R[id]['bounds_max'][k]<p['bounds_max'][k]+.001 for k in range(3)),(id,'dans la prostate')
    for side,sign in (('droit',-1),('gauche',1)):
        for k in ('vas_deferens','ejaculatory_duct'): assert sign*(R[f'{k}_{side}']['bounds_min'][0]+R[f'{k}_{side}']['bounds_max'][0])>0,(k,side)
        assert R[f'vas_deferens_{side}']['bounds_min'][1]<M[f'epididymis_{side}']['bounds_max'][1],'part de l\'épididyme'
        assert R[f'vas_deferens_{side}']['bounds_max'][1]>M['bladder']['bounds_max'][1],'passe au-dessus de la vessie'
    print(f'V23_GLB_OK {len(ids)} maillages, {total} triangles, 0 de surface nulle')
