"""Structural, provenance and placement checks of the V31 eye muscles (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
MUSCLES=['rectus_superior','rectus_inferior','rectus_medial','rectus_lateral','oblique_superior','oblique_inferior']
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']; female=read('female_manifest.json'); total=0
    for sex,records in (('male',read('hubmap_male_manifest.json')),('female',female)):
        assert {k for k in records if k.startswith('eye_muscle_')}=={f'eye_muscle_{m}_{s}' for m in MUSCLES for s in ('droit','gauche')},sex
        for side,sign in (('droit',-1),('gauche',1)):
            box=lambda id:(records[id]['bounds_min'],records[id]['bounds_max']); middle=lambda id:[(a+b)/2 for a,b in zip(*box(id))]
            eye=middle(f'eye_sclera_{side}'); low,high=box(f'eye_sclera_{side}'); at={}
            for m in MUSCLES:
                id=f'eye_muscle_{m}_{side}'; r=records[id]; at[m]=middle(id)
                assert r['origin']=='native' and all(n.startswith('VH_M_' if sex=='male' else 'VH_F_') and 'extraocular' in n for n in r['source_nodes']),(sex,id)
                assert at[m][0]*sign>0 and r['bounds_max'][2]<high[2] and all(low[k]-.012<r['bounds_min'][k] and r['bounds_max'][k]<high[k]+.012 for k in range(2)),(sex,id)
                if m!='oblique_inferior': assert low[2]-.022<r['bounds_min'][2]<low[2]-.008,(sex,id,"s'attache au fond de l'orbite")
                triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,id,degenerate); total+=triangles
            assert at['rectus_superior'][1]>eye[1]>at['rectus_inferior'][1] and at['oblique_superior'][1]>eye[1]>at['oblique_inferior'][1],(sex,side,'haut et bas')
            assert at['rectus_medial'][0]*sign<at['rectus_lateral'][0]*sign and at['oblique_superior'][0]*sign<at['rectus_superior'][0]*sign,(sex,side,'nez et tempe')
    print(f'V31_GLB_OK 24 maillages, {total} triangles, 0 de surface nulle')
