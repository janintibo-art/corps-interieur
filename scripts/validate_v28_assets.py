"""Structural, provenance and placement checks of the V28 lungs (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
LOBES={'droit':['upper','middle','lower'],'gauche':['upper','lower']}
BASE=['superior','basal_medial','basal_anterior','basal_lateral','basal_posterior']
SEGMENTS={'droit':{'upper':['apical','posterior','anterior'],'middle':['lateral','medial'],'lower':BASE},'gauche':{'upper':['apical','posterior','anterior','lingular_superior','lingular_inferior'],'lower':BASE}}
FMA={('upper','droit'):'FMA7333',('middle','droit'):'FMA7383',('lower','droit'):'FMA7337',('upper','gauche'):'FMA7370',('lower','gauche'):'FMA7371'}
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']; body=read('bodyparts3d_manifest.json'); derived=read('lungs_v28_manifest.json'); total=0
    wanted={f'lung_lobe_{l}_{s}' for s in LOBES for l in LOBES[s]}|{f'bronchi_{l}_{s}' for s in LOBES for l in LOBES[s]+['main']}|{f'lung_segment_{k}_{s}' for s in SEGMENTS for l in SEGMENTS[s] for k in SEGMENTS[s][l]}
    assert set(derived)==wanted and len(wanted)==32
    for sex,records,organs in (('male',derived,body),('female',read('female_manifest.json'),read('female_manifest.json'))):
        assert {k for k in records if k.startswith(('lung_lobe_','lung_segment_','bronchi_'))}==wanted,sex
        inside=lambda a,b,gap:all(b['bounds_min'][k]-gap<a['bounds_min'][k] and a['bounds_max'][k]<b['bounds_max'][k]+gap for k in range(3))
        middle=lambda id:[(a+b)/2 for a,b in zip(records[id]['bounds_min'],records[id]['bounds_max'])]
        for id in wanted:
            r=records[id]; assert r['origin']=='derived' and all(r['sha256_stl'][f]==body['bronchi' if f=='FMA7409' else 'lung_'+id.rsplit('_',1)[1]]['sha256_stl'][f] for f in r['fma']),(sex,id)
            triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,id,degenerate); total+=triangles
        for side,table in SEGMENTS.items():
            for lobe,keys in table.items():
                whole=records[f'lung_lobe_{lobe}_{side}']; assert whole['fma']==[FMA[lobe,side]] and inside(whole,organs['lung_'+side],.001),(sex,lobe,side)
                assert inside(records[f'bronchi_{lobe}_{side}'],whole,.008),(sex,lobe,side,'bronches')
                for k in keys:
                    r=records[f'lung_segment_{k}_{side}']; assert inside(r,whole,.004) and len(r['source_nodes'])==1 and r['source_nodes'][0].startswith('VH_M_' if sex=='male' else 'VH_F_'),(sex,k,side)
            seg=lambda k:middle(f'lung_segment_{k}_{side}')
            assert seg('apical')[1]>seg('anterior')[1] and seg('posterior')[2]<seg('anterior')[2] and seg('superior')[1]>seg('basal_posterior')[1] and seg('basal_posterior')[2]<seg('basal_anterior')[2] and abs(seg('basal_medial')[0])<abs(seg('basal_lateral')[0]),(sex,side)
    print(f'V28_GLB_OK 64 maillages, {total} triangles, 0 de surface nulle')
