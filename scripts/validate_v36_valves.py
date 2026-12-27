"""Checks of the four rebuilt heart valves: closed shape, way to the open shape, placement (stdlib only)."""
import json, struct
from validate_v10_assets import ROOT, validate_glb
LEAFLETS={'valve_mitral':2,'valve_tricuspid':3,'valve_pulmonary':3,'valve_aortic':3}
def attributes(path):
    raw=path.read_bytes(); n=struct.unpack_from('<I',raw,12)[0]; doc=json.loads(raw[20:20+n]); data=raw[28+n:]; out={}
    for name,i in doc['meshes'][0]['primitives'][0]['attributes'].items():
        a=doc['accessors'][i]; st=struct.Struct({('VEC3',5126):'<3f',('VEC2',5126):'<2f',('VEC4',5121):'<4B'}[a['type'],a['componentType']])
        start=doc['bufferViews'][a['bufferView']]['byteOffset']; out[name]=[st.unpack_from(data,start+k*st.size) for k in range(a['count'])]
    return out
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']; body=read('bodyparts3d_manifest.json'); female=read('female_manifest.json'); male=read('valves_v36_manifest.json'); total=0
    assert set(male)==set(LEAFLETS) and not set(LEAFLETS)&(set(body)|set(read('hubmap_male_manifest.json')))
    for sex,records,heart in (('male',male,body['heart']),('female',female,female['heart'])):
        for id,leaflets in LEAFLETS.items():
            r=records[id]; assert r['origin']=='rebuilt' and 'reconstituée' in r['note'],id
            count,degenerate,_=validate_glb(ROOT/r['asset']); assert count==r['triangles'] and degenerate==0,(sex,id); total+=count
            a=attributes(ROOT/r['asset']); assert set(a)=={'POSITION','NORMAL','TEXCOORD_0','TEXCOORD_1','COLOR_0'},id
            opened=[tuple(p[k]+d/20 for k,d in enumerate((*u,v[0]))) for p,u,v in zip(a['POSITION'],a['TEXCOORD_0'],a['TEXCOORD_1'])]
            way=[sum((x-y)**2 for x,y in zip(p,q))**.5 for p,q in zip(a['POSITION'],opened)]
            assert .006<max(way)<.03 and sum(w<1e-6 for w in way)>300,(sex,id,max(way))  # le bord libre bouge, l'anneau reste en place
            # Fermés, les feuillets se rejoignent dans le passage ; ouverts, ils le dégagent.
            ring=[p for p,w in zip(a['POSITION'],way) if w<1e-6]
            edge=[i for i,w in enumerate(way) if w>.6*max(way)]; spread=lambda points:sum(sum((p[k]-m)**2 for p in points) for k in range(3) for m in [sum(p[k] for p in points)/len(points)])/len(points)
            assert spread([opened[i] for i in edge])>1.8*spread([a['POSITION'][i] for i in edge]),(sex,id)
            for p in a['POSITION']+opened: assert all(heart['bounds_min'][k]-.004<p[k]<heart['bounds_max'][k]+.004 for k in range(3)),(sex,id,p)
    motion=(ROOT/'scripts/living.gd').read_text(); assert 'living_valves' in motion and 'living_valves' in (ROOT/'shaders/living.gdshaderinc').read_text()
    for f in ('living.gdshader','anatomical_cut.gdshader','super_tissue.gdshaderinc'): assert 'open_valve(VERTEX, UV, UV2)' in (ROOT/'shaders'/f).read_text(),f
    print(f'V36_VALVES_OK 8 valves reconstruites, {total} triangles')
