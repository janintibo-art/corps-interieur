"""Structural, provenance and placement checks of the V24 heart (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
PIECES=['ventricle_left','ventricle_right','atrium_right','atrium_left','ventricular_septum']
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']
    derived=read('heart_v24_manifest.json'); female=read('female_manifest.json'); body=read('bodyparts3d_manifest.json'); total=0
    assert set(derived)==set(PIECES)
    for sex,records,organs in (('male',{**derived,'valve_aortic':read('hubmap_male_manifest.json')['valve_aortic']},body),('female',female,female)):
        middle=lambda id,r=records,o=organs:[(a+b)/2 for a,b in zip((r.get(id) or o[id])['bounds_min'],(r.get(id) or o[id])['bounds_max'])]
        heart=organs['heart']
        for id in PIECES+['valve_aortic']:
            r=records[id]; assert r['origin']==('native' if id=='valve_aortic' else 'derived'),id
            if id!='valve_aortic':
                assert r['fma']==['FMA7274'] and r['sha256_stl']['FMA7274']==body['heart']['sha256_stl']['FMA7274'],id
                assert all(r['bounds_min'][k]>heart['bounds_min'][k]-.002 and r['bounds_max'][k]<heart['bounds_max'][k]+.002 for k in range(3)),(sex,id)
            triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,id,degenerate); total+=triangles
        x=lambda id:middle(id)[0]; z=lambda id:middle(id)[2]
        assert x('atrium_right')<x('ventricle_right')<x('ventricle_left') and z('atrium_left')<z('ventricle_left') and z('ventricle_right')>z('atrium_right'),sex
        assert x('ventricle_right')<x('ventricular_septum')<x('ventricle_left')+.01,sex
        gap=sum((a-b)**2 for a,b in zip(middle('valve_aortic'),middle('valve_pulmonary')))**.5; assert .015<gap<.05,(sex,gap)
        assert z('valve_aortic')<z('valve_pulmonary'),(sex,'aortique en arrière de la pulmonaire')
    print(f'V24_GLB_OK 12 maillages, {total} triangles, 0 de surface nulle')
