"""Structural, provenance and placement checks of the V32 thymus, tonsils and lymph node (stdlib only)."""
import json
from validate_v10_assets import ROOT, validate_glb
LOBES={'thymus_lobe_droit':'FMA71194','thymus_lobe_gauche':'FMA71195'}
TONSILS=['tonsil_palatine_droit','tonsil_palatine_gauche']
NODE=['lymph_node_'+k for k in ('capsule','medulla','afferent','efferent')]
if __name__=='__main__':
    read=lambda n:json.loads((ROOT/'data'/n).read_text())['parts']; body=read('bodyparts3d_manifest.json'); derived=read('lymphatic_v32_manifest.json'); female=read('female_manifest.json'); total=0
    assert set(derived)==set(LOBES)
    for sex,records,organs in (('male',{**read('hubmap_male_manifest.json'),**derived},body),('female',female,female)):
        low=lambda r,k:r['bounds_min'][k]; high=lambda r,k:r['bounds_max'][k]
        for id in [*LOBES,*TONSILS,*NODE]:
            r=records[id]
            if id in LOBES: assert r['origin']=='derived' and r['fma']==[LOBES[id]] and r['sha256_stl'][LOBES[id]]==body['thymus']['sha256_stl'][LOBES[id]] and all(low(organs['thymus'],k)-1e-5<=low(r,k) and high(r,k)<=high(organs['thymus'],k)+1e-5 for k in range(3)),(sex,id)
            else: assert r['origin']=='native' and all(n.startswith('VH_M_' if sex=='male' else 'VH_F_') for n in r['source_nodes']),(sex,id)
            triangles,degenerate,_=validate_glb(ROOT/r['asset']); assert triangles==r['triangles'] and degenerate==0,(sex,id,degenerate); total+=triangles
        for id,sign in zip(TONSILS,(-1,1)):
            r=records[id]; assert low(r,0)*sign>0 and high(r,0)*sign>0 and low(r,1)>high(organs['hyoid'],1) and high(r,1)<low(organs['palatine_'+id.split('_')[-1]],1)+.002,(sex,id)
        capsule=records[NODE[0]]; assert all(low(capsule,k)-.0005<low(records[NODE[1]],k) and high(records[NODE[1]],k)<high(capsule,k)+.0005 for k in range(3)),(sex,'médulla dans la capsule')
        assert high(records[NODE[2]],1)<high(records[NODE[3]],1) and .015<high(capsule,0)-low(capsule,0)<.022,(sex,'ganglion en grandeur réelle')
        assert low(capsule,2)>high(organs['l3'],2) and low(organs['small_intestine'],1)<low(capsule,1)<high(organs['small_intestine'],1),(sex,'ganglion devant la colonne')
    print(f'V32_GLB_OK 16 maillages, {total} triangles, 0 de surface nulle')
