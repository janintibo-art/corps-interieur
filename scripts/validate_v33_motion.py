"""Checks of the V33 motion landmarks against the meshes they were measured on (stdlib only)."""
import json
from validate_v10_assets import ROOT
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text()); motion=read('motion_v33.json'); body=read('bodyparts3d_manifest.json')['parts']; cut={**read('heart_v24_manifest.json')['parts']}; female=read('female_manifest.json')['parts']
    assert set(motion)=={'male','female'}
    for sex,parts in (('male',{**body,**cut}),('female',female)):
        m=motion[sex]; box=lambda id:(parts[id]['bounds_min'],parts[id]['bounds_max']); low,high=box('heart')
        assert all(low[k]<m['heart_base'][k]<high[k] for k in range(3)) and abs(sum(v*v for v in m['heart_axis'])-1)<1e-3,sex
        apex=[m['heart_base'][k]+m['heart_axis'][k]*m['heart_apex'] for k in range(3)]; assert all(low[k]-.02<apex[k]<high[k]+.02 for k in range(3)) and m['heart_axis'][0]>0 and m['heart_axis'][1]<0 and m['heart_axis'][2]>0,(sex,'la pointe va à gauche, en bas et en avant')
        lungs=max(box('lung_droit')[1][1],box('lung_gauche')[1][1]); assert abs(m['lung_top']-lungs)<1e-3 and m['belly_low']<m['diaphragm_low']<m['dome']<m['lung_top'] and m['spine_front']<m['chest_front'],sex
        assert .04<m['heart_radius']<.08 and .04<m['heart_apex']<.1 and .08<m['chest_side']<.16,sex
    globals_=(ROOT/'project.godot').read_text(); shader=(ROOT/'shaders/living.gdshaderinc').read_text()
    names=[l.split()[3].rstrip(';') for l in shader.splitlines() if l.startswith('global uniform')]; assert len(names)==7 and all(n+'={' in globals_ for n in names),names
    print('V33_MOTION_OK 2 corps, 7 réglages partagés')
