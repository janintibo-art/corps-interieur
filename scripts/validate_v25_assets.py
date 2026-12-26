"""Structural, provenance and placement checks of the V25 eyes (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
PIECES=['sclera','cornea','choroid','retina','macula','optic_disc','vitreous','lens','iris','ciliary_body','zonule']
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']; total=0
    for sex,records,globes in (('male',read('hubmap_male_manifest.json'),read('bodyparts3d_manifest.json')['eyeballs']),('female',read('female_manifest.json'),read('female_manifest.json')['eyeballs'])):
        assert {k for k in records if k.startswith('eye_') and not k.startswith('eye_muscle_')}=={f'eye_{p}_{s}' for p in PIECES for s in ('droit','gauche')},sex
        for side,sign in (('droit',-1),('gauche',1)):
            box=lambda p:(records[f'eye_{p}_{side}']['bounds_min'],records[f'eye_{p}_{side}']['bounds_max'])
            middle=lambda p:[(a+b)/2 for a,b in zip(*box(p))]
            inside=lambda p,q,gap=.0005:all(box(p)[0][k]>box(q)[0][k]-gap and box(p)[1][k]<box(q)[1][k]+gap for k in range(3))
            for p in PIECES:
                r=records[f'eye_{p}_{side}']; assert r['origin']=='native' and all(n.startswith('VH_M_' if sex=='male' else 'VH_F_') for n in r['source_nodes']),(sex,p)
                assert middle(p)[0]*sign>0 and all(globes['bounds_min'][k]-.002<r['bounds_min'][k] and r['bounds_max'][k]<globes['bounds_max'][k]+.002 for k in range(3)),(sex,p,side)
                triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,p,degenerate); total+=triangles
            assert inside('choroid','sclera') and inside('retina','choroid') and inside('vitreous','retina',.001),(sex,side,'couches emboîtées')
            z=lambda p:middle(p)[2]
            assert z('cornea')>z('iris')>z('lens')>z('vitreous')>z('macula'),(sex,side,"d'avant en arrière")
            assert abs(middle('macula')[0])>abs(middle('optic_disc')[0]),(sex,side,'papille du côté du nez')
    print(f'V25_GLB_OK 44 maillages, {total} triangles, 0 de surface nulle')
