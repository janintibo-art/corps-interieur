"""Structural, provenance and placement checks of the V27 larynx (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
sides=lambda *names:{f'larynx_{n}_{s}' for n in names for s in ('droit','gauche')}
CARTILAGES={'larynx_cricoid','larynx_epiglottis'}|sides('arytenoid','corniculate')
MUSCLES={'larynx_vocalis','larynx_interarytenoid','larynx_thyroepiglottic'}|sides('cricothyroid','posterior_cricoarytenoid','lateral_cricoarytenoid','thyroarytenoid')
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']; total=0
    for sex,records,organs in (('male',read('hubmap_male_manifest.json'),read('bodyparts3d_manifest.json')),('female',read('female_manifest.json'),read('female_manifest.json'))):
        assert {k for k in records if k.startswith('larynx_')}==CARTILAGES|MUSCLES,sex
        middle=lambda id:[(a+b)/2 for a,b in zip((records.get(id) or organs[id])['bounds_min'],(records.get(id) or organs[id])['bounds_max'])]
        for id in CARTILAGES|MUSCLES:
            r=records[id]; borrowed=sex=='female' and id in MUSCLES
            assert r['origin']==('male_atlas' if borrowed else 'native') and all(n.startswith('VH_M_' if sex=='male' or borrowed else 'VH_F_') for n in r['source_nodes']),(sex,id)
            assert (middle(id)[0]<0)==id.endswith('_droit') or not id.endswith(('_droit','_gauche')),(sex,id)
            assert organs['trachea']['bounds_max'][1]-.03<middle(id)[1]<organs['hyoid']['bounds_max'][1],(sex,id)
            triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,id,degenerate); total+=triangles
        y=lambda id:middle(id)[1]; z=lambda id:middle(id)[2]
        assert y('larynx_cricoid')<y('larynx_arytenoid_droit')<y('larynx_corniculate_droit')<y('larynx_epiglottis') and y('larynx_cricoid')<y('laryngeal_cartilage'),sex
        assert z('larynx_epiglottis')<z('hyoid') and z('larynx_posterior_cricoarytenoid_droit')<z('larynx_cricothyroid_droit') and z('larynx_arytenoid_droit')<z('laryngeal_cartilage'),sex
    print(f'V27_GLB_OK 34 maillages, {total} triangles, 0 de surface nulle')
