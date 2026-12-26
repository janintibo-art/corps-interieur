"""Structural, provenance and placement checks of the V21 spinal cord (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
ORDER=[f'c{i}' for i in range(1,9)]+[f't{i}' for i in range(1,13)]+[f'l{i}' for i in range(1,6)]+[f's{i}' for i in range(1,6)]
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']
    total=0
    for sex,records,bones,count in (('male',read('hubmap_male_manifest.json'),read('bodyparts3d_manifest.json'),30),('female',read('female_manifest.json'),read('female_manifest.json'),29)):
        cord=[s for s in ORDER if 'cord_'+s in records]; assert len(cord)==count and 'spinal' in records
        for id in ['spinal']+['cord_'+s for s in cord]:
            r=records[id]; assert r['origin']=='native' and all(n.startswith('VH_M_' if sex=='male' else 'VH_F_') for n in r['source_nodes'])
            triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,id,degenerate); total+=triangles
            assert abs(r['bounds_min'][0]+r['bounds_max'][0])<.012,(sex,id)
        middle=[records['cord_'+s]['bounds_min'][1]+records['cord_'+s]['bounds_max'][1] for s in cord]; assert middle==sorted(middle,reverse=True),sex
        low,high=records['spinal']['bounds_min'][1],records['spinal']['bounds_max'][1]
        assert abs(high-bones['medulla']['bounds_min'][1])<.006,(sex,'raccord à la moelle allongée')
        assert bones['l2']['bounds_min'][1]<low<bones['t12']['bounds_max'][1],(sex,'fin de la moelle')
    print(f'V21_GLB_OK 61 maillages, {total} triangles, 0 de surface nulle')
