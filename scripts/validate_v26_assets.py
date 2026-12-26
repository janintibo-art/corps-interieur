"""Structural, provenance and placement checks of the V26 kidneys (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
PIECES=['cortex','columns','pyramids','minor_calyces','major_calyces','pelvis']
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']; total=0
    for sex,records,organs in (('male',read('hubmap_male_manifest.json'),read('bodyparts3d_manifest.json')),('female',read('female_manifest.json'),read('female_manifest.json'))):
        assert {k for k in records if k.startswith('kidney_')}-{'kidney_droit','kidney_gauche'}=={f'kidney_{p}_{s}' for p in PIECES for s in ('droit','gauche')},sex
        for side in ('droit','gauche'):
            kidney=organs[f'kidney_{side}']; box=lambda p:(records[f'kidney_{p}_{side}']['bounds_min'],records[f'kidney_{p}_{side}']['bounds_max'])
            middle=lambda p:[(a+b)/2 for a,b in zip(*box(p))]
            for p in PIECES:
                r=records[f'kidney_{p}_{side}']; assert r['origin']=='native' and all(n.startswith('VH_M_' if sex=='male' else 'VH_F_') for n in r['source_nodes']),(sex,p)
                gap=.003 if p!='pelvis' else .012  # le bassinet sort du rein par le hile
                assert all(kidney['bounds_min'][k]-gap<r['bounds_min'][k] and r['bounds_max'][k]<kidney['bounds_max'][k]+gap for k in range(3)),(sex,p,side)
                triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,p,degenerate); total+=triangles
            assert all(box('cortex')[0][k]<box('pyramids')[0][k] and box('pyramids')[1][k]<box('cortex')[1][k] for k in range(3)),(sex,side,'pyramides dans le cortex')
            x=lambda p:abs(middle(p)[0]); assert x('pelvis')<x('pyramids'),(sex,side,'du hile vers le bord')
            assert 8<=sum('pyramid' in n for n in records[f'kidney_pyramids_{side}']['source_nodes'])<=12,(sex,side)
    print(f'V26_GLB_OK 24 maillages, {total} triangles, 0 de surface nulle')
