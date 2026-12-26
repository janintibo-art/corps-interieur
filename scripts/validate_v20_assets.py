"""Structural and provenance checks of the V20 HuBMAP parts (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
if __name__=='__main__':
    male=json.loads((ROOT/'data/hubmap_male_manifest.json').read_text()); male['parts']={k:r for k,r in male['parts'].items() if k.startswith(('ligament_','meniscus_'))}; female=json.loads((ROOT/'data/female_manifest.json').read_text())['parts']
    catalog={p['id']:p for p in json.loads((ROOT/'data/catalog.json').read_text())}
    bodyparts=json.loads((ROOT/'data/bodyparts3d_manifest.json').read_text())['parts']
    assert male['license']=='CC BY 4.0' and not set(male['parts'])&set(bodyparts)
    new={k:r for k,r in female.items() if r['origin']=='native' and k.startswith(('ligament_','meniscus_'))}
    assert len(male['parts'])==16 and len(new)==27 and set(male['parts'])<set(new)
    total=0
    for sex,prefix,records in (('male','VH_M_',male['parts']),('female','VH_F_',new)):
        for id,r in records.items():
            assert catalog[id]['sex'] in ('both',sex) and r['asset']==f'models/{sex}/{id}.glb' and r['note']
            assert all(n.startswith(prefix) for n in r['source_nodes'])
            count,degenerate,digest=validate_glb(ROOT/r['asset']); assert count==r['triangles'] and degenerate==0,(id,degenerate)
            middle=r['bounds_min'][0]+r['bounds_max'][0]
            if id.endswith('_droit'): assert middle<0,id
            if id.endswith('_gauche'): assert middle>0,id
            total+=count
        bones=bodyparts if sex=='male' else female
        for side in ('droit','gauche'):
            top=bones['tibia_'+side]['bounds_max'][1]
            for key in ('medial','lateral'): assert abs(records[f'meniscus_{key}_{side}']['bounds_min'][1]-top)<.03,(sex,key,side)
            assert abs(records['meniscus_medial_'+side]['bounds_min'][0]+records['meniscus_medial_'+side]['bounds_max'][0])<abs(records['meniscus_lateral_'+side]['bounds_min'][0]+records['meniscus_lateral_'+side]['bounds_max'][0])
    print(f'V20_GLB_OK {len(male["parts"])} pièces masculines, {len(new)} féminines, {total} triangles, 0 de surface nulle')
