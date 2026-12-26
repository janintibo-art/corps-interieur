"""Structural, provenance and placement checks of the V30 pancreas, small intestine and colon (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
PANCREAS=['pancreas_head','pancreas_neck','pancreas_body','pancreas_tail']
DUODENUM=['duodenum_superior','duodenum_descending','duodenum_horizontal','duodenum_ascending']
COLON=['colon_caecum','colon_ascending','colon_hepatic_flexure','colon_transverse','colon_splenic_flexure','colon_descending','colon_sigmoid']
WHOLE={**{i:('pancreas','FMA7198nsn') for i in PANCREAS},**{i:('small_intestine','FMA7206') for i in DUODENUM},'jejunum':('small_intestine','FMA7207'),'ileum':('small_intestine','FMA7208'),**{i:('colon','FMA14543nsn') for i in COLON}}
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']; body=read('bodyparts3d_manifest.json'); derived=read('digestive_v30_manifest.json'); female=read('female_manifest.json'); total=0
    assert set(derived)==set(WHOLE)
    for sex,records,organs in (('male',derived,body),('female',female,female)):
        for id,(organ,fma) in WHOLE.items():
            r,o=records[id],organs[organ]; assert r['origin']=='derived' and r['fma']==[fma] and r['sha256_stl'][fma]==body[organ]['sha256_stl'][fma],(sex,id)
            assert all(o['bounds_min'][k]-1e-5<=r['bounds_min'][k] and r['bounds_max'][k]<=o['bounds_max'][k]+1e-5 for k in range(3)),(sex,id)
            triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,id,degenerate); total+=triangles
        for organ in ('pancreas','colon','small_intestine'): # together the pieces span the whole organ
            for k in range(3):
                ids=[i for i in WHOLE if WHOLE[i][0]==organ]; assert abs(min(records[i]['bounds_min'][k] for i in ids)-organs[organ]['bounds_min'][k])<1e-4 and abs(max(records[i]['bounds_max'][k] for i in ids)-organs[organ]['bounds_max'][k])<1e-4,(sex,organ,k)
        x,y=(lambda id,k=k:(records[id]['bounds_min'][k]+records[id]['bounds_max'][k])/2 for k in range(2))
        assert x('pancreas_head')<x('pancreas_neck')<x('pancreas_body')<x('pancreas_tail'),sex
        assert y('duodenum_superior')>y('duodenum_descending')>y('duodenum_horizontal') and x('duodenum_descending')<x('duodenum_horizontal')<x('duodenum_ascending'),sex
        assert y('colon_caecum')<y('colon_ascending')<y('colon_hepatic_flexure')<y('colon_splenic_flexure') and y('colon_sigmoid')<y('colon_descending')<y('colon_splenic_flexure') and x('colon_ascending')<x('colon_transverse')<x('colon_descending') and y('jejunum')>y('ileum'),sex
    print(f'V30_GLB_OK {2*len(WHOLE)} maillages, {total} triangles, 0 de surface nulle')
