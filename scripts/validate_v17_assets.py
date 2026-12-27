"""Contrôle des maillages féminins V17 (bibliothèque standard uniquement)."""
import json
from validate_v10_assets import ROOT, M, validate_glb
F=json.loads((ROOT/'data/female_manifest.json').read_text())
CATALOG={p['id']:p for p in json.loads((ROOT/'data/catalog.json').read_text())}
if __name__=='__main__':
    parts=F['parts']; total=0; degenerates=0
    adapted={k for k,r in parts.items() if r['origin']=='adapted'}; derived={k for k,r in parts.items() if r['origin']=='derived'}; borrowed={k for k,r in parts.items() if r['origin']=='male_atlas'}; rebuilt={k for k,r in parts.items() if r['origin']=='rebuilt'}; native=set(parts)-adapted-derived-borrowed-rebuilt
    assert all(k.startswith('larynx_') for k in borrowed)  # validate_v27_assets.py
    assert {k for k in derived if not k.startswith(('lung_','bronchi_','liver_segment_','pancreas_','duodenum_','colon_','thymus_lobe_')) and k not in ('jejunum','ileum')}=={'ventricle_left','ventricle_right','atrium_left','atrium_right','ventricular_septum'}  # validate_v24_assets.py, validate_v28_assets.py, validate_v30_assets.py, validate_v32_assets.py
    assert native=={'skin','bladder','uterus','vagina'}|{f'{n}_{s}' for n in ('mammary_gland','uterine_tube','ovary') for s in ('droit','gauche')}|{k for k in native if k.startswith(('ligament_','meniscus_','cord_','eye_','kidney_','larynx_','bile_duct_','pancreatic_duct_','hepatic_vein_','tonsil_palatine_','lymph_node_')) or k in ('spinal','portal_vein')}  # validate_v20_assets.py, validate_v21_assets.py, validate_v25_assets.py, validate_v26_assets.py, validate_v27_assets.py, validate_v29_assets.py, validate_v32_assets.py
    assert rebuilt=={'valve_mitral','valve_tricuspid','valve_pulmonary','valve_aortic'}  # validate_v36_valves.py
    assert adapted==set(M)-{'skin','bladder','prostate','testis_droit','testis_gauche','urethra_male','epididymis_droit','epididymis_gauche','seminal_vesicle_droit','seminal_vesicle_gauche'}
    assert {p.stem for p in (ROOT/'models/female').glob('*.glb')}==set(parts)
    for id,r in parts.items():
        assert CATALOG[id]['sex']!='male',id
        count,degenerate,_=validate_glb(ROOT/r['asset'])
        assert count==r['triangles'],(id,count,r['triangles'])
        if id in adapted: assert count==validate_glb(ROOT/M[id]['asset'])[0] and r['fma']==M[id]['fma'],id  # même découpage que l'homme
        else: assert degenerate==0 and (id in derived|rebuilt or r['source_nodes']),id
        total+=count;degenerates+=degenerate
    print(f'V17_GLB_OK {len(parts)} maillages féminins ({len(native)} réels, {len(adapted)+len(derived)+len(borrowed)} adaptés, {len(rebuilt)} reconstruits), {total} triangles, {degenerates} triangles de surface nulle')
    assert degenerates==0
