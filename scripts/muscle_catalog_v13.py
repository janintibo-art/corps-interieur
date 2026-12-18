"""Original introductory French fiches for V13 axial musculature."""
import json
from pathlib import Path
BACK="11-3-axial-muscles-of-the-head-neck-and-back"
TRUNK="11-4-axial-muscles-of-the-abdominal-wall-and-thorax"
UPPER="11-5-muscles-of-the-pectoral-girdle-and-upper-limbs"
DEFS={
"trapezius":("Trapèze","Surface postérieure du cou et du haut du dos","Mobilise et stabilise la scapula ; ses portions agissent différemment.","Les portions ascendante, transverse et descendante sont réunies dans le maillage.",["occipital","scapula","clavicle","c7","t12"],UPPER),
"rhomboid_major":("Grand rhomboïde","Sous le trapèze, entre rachis thoracique et bord médial de la scapula","Rétraction et stabilisation de la scapula.","Muscle plat, en profondeur du trapèze.",["t5","scapula","@rhomboid_minor"],UPPER),
"rhomboid_minor":("Petit rhomboïde","Entre la région cervicothoracique et le bord médial de la scapula","Participe à la rétraction et à la stabilisation scapulaire.","Situé au-dessus du grand rhomboïde.",["c7","t1","scapula","@rhomboid_major"],UPPER),
"serratus_anterior":("Dentelé antérieur","Paroi latérale du thorax, sous la scapula","Protraction de la scapula, rotation vers le haut et maintien contre le thorax.","Ses faisceaux costaux forment une série de digitations.",["scapula","@pectoralis_minor"],UPPER),
"pectoralis_minor":("Petit pectoral","Sous le grand pectoral, entre côtes et processus coracoïde","Stabilise et attire la scapula en avant et vers le bas.","Muscle triangulaire profond de la région pectorale.",["scapula","pectoralis","@serratus_anterior"],UPPER),
"subclavius":("Subclavier","Sous la clavicule, près de la première côte","Participe au maintien et à l'abaissement de la clavicule.","Petit muscle allongé de la région sous-claviculaire.",["clavicle","sternum"],UPPER),
"external_oblique":("Oblique externe de l’abdomen","Couche superficielle de la paroi abdominale latérale","Participe à la flexion, à la rotation opposée du tronc et à la compression abdominale.","Les fibres descendent obliquement vers la partie médiale de la paroi.",["pelvis","rectus","@internal_oblique"],TRUNK),
"internal_oblique":("Oblique interne de l’abdomen","Sous l’oblique externe, paroi abdominale latérale","Participe à la flexion, à la rotation du même côté et à la compression abdominale.","Couche intermédiaire aux fibres orientées différemment de celles de l’oblique externe.",["pelvis","@external_oblique","@transversus_abdominis"],TRUNK),
"transversus_abdominis":("Transverse de l’abdomen","Couche profonde de la paroi abdominale antérolatérale","Comprime le contenu abdominal et participe à la stabilité du tronc.","Fibres majoritairement transversales ; les aponévroses ne sont pas séparées ici.",["pelvis","@internal_oblique","rectus"],TRUNK),
"quadratus_lumborum":("Carré des lombes","Paroi postérieure de l’abdomen entre le bassin et la douzième côte","Inclinaison latérale du tronc et stabilisation lombaire.","Muscle profond proche des processus transverses lombaires.",["pelvis","l1","l4","@psoas_major"],TRUNK),
"multifidus":("Multifide","En profondeur des muscles du dos, le long du rachis","Stabilise les segments vertébraux et contribue à l’extension et à la rotation.","Groupe de faisceaux courts reliant plusieurs étages vertébraux.",["sacrum","l5","t12","@longissimus_thoracis"],BACK),
"longissimus_thoracis":("Longissimus du thorax","Région dorsolombaire, colonne intermédiaire des érecteurs du rachis","Extension et inclinaison latérale du rachis.","Portion thoracique du longissimus, proche des côtes et des vertèbres.",["t5","l1","@iliocostalis_lumborum","@multifidus"],BACK),
"iliocostalis_lumborum":("Ilio-costal des lombes","Colonne latérale des érecteurs du rachis, région dorsolombaire","Extension et inclinaison latérale du rachis.","Portion lombaire de l’ilio-costal, près de la crête iliaque et des côtes inférieures.",["pelvis","l5","@longissimus_thoracis"],BACK),
"splenius_capitis":("Splénius de la tête","Nuque, sous le trapèze","Extension de la tête, rotation et inclinaison du même côté.","Faisceaux obliques vers la région mastoïdienne et occipitale.",["occipital","temporal","c7","@splenius_cervicis"],BACK),
"splenius_cervicis":("Splénius du cou","Région postérieure du cou, sous le splénius de la tête","Extension, rotation et inclinaison cervicales.","Faisceaux vers les vertèbres cervicales supérieures.",["c1","c2","t5","@splenius_capitis"],BACK),
"sternocleidomastoid":("Sterno-cléido-mastoïdien","Face antérolatérale du cou","Incline la tête du même côté et la fait tourner vers le côté opposé.","Relie sternum et clavicule à la région mastoïdienne.",["sternum","clavicle","temporal"],BACK),
"levator_scapulae":("Élévateur de la scapula","Du cou supérieur au bord médial supérieur de la scapula","Élève la scapula et contribue à sa rotation vers le bas.","Muscle allongé reliant cervicales et scapula.",["c1","c4","scapula","@rhomboid_minor"],UPPER),
"longus_capitis":("Long de la tête","Plan prévertébral profond, devant le rachis cervical","Contribue à la flexion de la tête.","Muscle de la région cervicale profonde rejoignant la base du crâne.",["occipital","c3","c6","@longus_colli"],BACK),
"longus_colli":("Long du cou","Plan prévertébral, en avant des vertèbres cervicales et thoraciques supérieures","Flexion et stabilisation cervicales.","Les portions obliques supérieure et inférieure et la portion verticale sont assemblées.",["c1","c7","t3","@longus_capitis"],BACK),
"semispinalis_capitis":("Semi-épineux de la tête","Nuque profonde, sous le splénius","Extension de la tête et contribution à la rotation opposée.","Faisceaux longs vers l’os occipital.",["occipital","c7","@splenius_capitis"],BACK),
}
ZONE_NAMES={"back":"Dos","chest":"Thorax musculaire","abdomen":"Paroi abdominale","neck":"Cou musculaire"}
def enrich_v13(parts,expansions,part):
    receipt=json.loads((Path(__file__).resolve().parents[1]/"data/bodyparts3d_v13_sources.json").read_text())
    idx={p["id"]:p for p in parts}
    for side in ("droit","gauche"):
        for key,z in [("pectoralis","chest"),("rectus","abdomen"),("latissimus","back")]:
            idx[f"{key}_{side}"]["muscle_zone"]=z
    new_links={}
    for key,(title,loc,func,detail,links,source) in DEFS.items():
        for side in ("droit","gauche"):
            ident=f"muscle_{key}_{side}"
            ids=receipt["structures"][ident]
            zone=receipt["zones"][ident]
            part(ident,f"{title} · {side}","muscles",ZONE_NAMES[zone],loc+" · côté "+side,func,"Muscle strié squelettique ou groupe de muscles.",[],source,"both")
            p=parts[-1]
            p.update(source_required=True,muscle_region="trunk",muscle_zone=zone,aliases=title+" "+key.replace("_"," ")+" "+" ".join(receipt["files"][i]["name"] for i in ids))
            p["mesh_notes"]="Assemblage des composants disponibles ; les portions ne sont pas sélectionnables séparément." if len(ids)>1 else "Maillage indépendant de la structure identifiée dans BodyParts3D ; les tendons ne sont pas isolés."
            expansions[ident]=(source,detail)
            idx[ident]=p
            new_links[ident]=(side,links)
    assert set(new_links)==set(receipt["structures"])
    for ident,(side,links) in new_links.items():
        for value in links:
            if value.startswith("@"):target="muscle_"+value[1:]+"_"+side
            else:
                target=value
                if target not in idx:target+="_"+side
            assert target in idx,(ident,target)
            for a,b in [(ident,target),(target,ident)]:
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]:idx[a]["related"].append(b)
