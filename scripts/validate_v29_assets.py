"""Structural, provenance and placement checks of the V29 liver and bile ducts (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
SEGMENTS=[f'liver_segment_{n}' for n in range(1,9)]
DUCTS=['bile_duct_hepatic_right','bile_duct_hepatic_left','bile_duct_hepatic_common','bile_duct_cystic','bile_duct_common','pancreatic_duct_main','pancreatic_duct_accessory']
VEINS=['portal_vein','hepatic_vein_right','hepatic_vein_middle','hepatic_vein_left']
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']; body=read('bodyparts3d_manifest.json'); derived=read('liver_v29_manifest.json'); female=read('female_manifest.json'); total=0
    assert set(derived)==set(SEGMENTS)
    for sex,records,organs in (('male',{**read('hubmap_male_manifest.json'),**derived},body),('female',female,female)):
        middle=lambda id:[(a+b)/2 for a,b in zip((records.get(id) or organs[id])['bounds_min'],(records.get(id) or organs[id])['bounds_max'])]
        inside=lambda a,b,gap:all(b['bounds_min'][k]-gap<a['bounds_min'][k] and a['bounds_max'][k]<b['bounds_max'][k]+gap for k in range(3))
        for id in SEGMENTS+DUCTS+VEINS:
            r=records[id]; assert all(n.startswith('VH_M_' if sex=='male' else 'VH_F_') for n in r['source_nodes']),(sex,id)
            if id in SEGMENTS: assert r['origin']=='derived' and r['fma']==['FMA7197'] and r['sha256_stl']==body['liver']['sha256_stl'] and inside(r,organs['liver'],.004),(sex,id)
            else: assert r['origin']=='native',(sex,id)
            triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,id,degenerate); total+=triangles
        x,y,z=(lambda id,k=k:middle(id)[k] for k in range(3)); s=lambda n:f'liver_segment_{n}'
        assert x(s(6))<x(s(4))<x(s(3)) and y(s(2))>y(s(3)) and y(s(8))>y(s(5)) and y(s(7))>y(s(6)) and z(s(8))>z(s(7)) and z(s(5))>z(s(6)) and z(s(1))<z(s(4)),sex
        assert x('hepatic_vein_right')<x('hepatic_vein_middle')<x('hepatic_vein_left') and y('bile_duct_common')<y('bile_duct_hepatic_common')<y('bile_duct_hepatic_left'),sex
        assert inside(records['pancreatic_duct_main'],organs['pancreas'],.012) and all(inside(records[v],organs['liver'],.008) for v in VEINS[1:]),sex
    print(f'V29_GLB_OK 38 maillages, {total} triangles, 0 de surface nulle')
