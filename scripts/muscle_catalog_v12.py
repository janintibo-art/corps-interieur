"""French starter fiches for the lower-limb source structures of V12.
All new geometry is genuine source data: no fabricated schematic fallback.
"""
import json
from pathlib import Path
SOURCE="11-6-appendicular-muscles-of-the-pelvic-girdle-and-lower-limbs"
# French name, position, principal actions, anatomical description, associated landmarks.
DEFS={
"iliacus":("Iliaque","Fosse iliaque, face interne de l'os coxal","Fléchit la hanche avec le grand psoas.","Les fibres rejoignent le tendon de l'ilio-psoas vers le petit trochanter du fémur.",["pelvis","femur","@psoas_major"]),
"psoas_major":("Grand psoas","Région lombaire et profondeur du bassin","Participe à la flexion de la hanche et à la stabilisation lombaire.","Muscle long s'étendant des vertèbres lombaires vers le petit trochanter ; associé à l'iliaque.",["l1","l2","l3","l4","l5","femur","@iliacus"]),
"gluteus_medius":("Moyen glutéal","Face latérale de l'ilium, sous une partie du grand glutéal","Abduction de la hanche et stabilisation du bassin lors de l'appui.","Muscle en éventail qui rejoint le grand trochanter ; ses portions ne sont pas isolées séparément.",["pelvis","femur","gluteus","@gluteus_minimus"]),
"gluteus_minimus":("Petit glutéal","Profondément sous le moyen glutéal","Abduction et contribution à la rotation médiale de la hanche.","Muscle entre la face externe de l'ilium et la région du grand trochanter.",["pelvis","femur","@gluteus_medius"]),
"obturator_internus":("Obturateur interne","Paroi interne du bassin, puis région fessière profonde","Rotation latérale et stabilisation de la hanche ; abduction lorsque la hanche est fléchie.","Son trajet se réfléchit vers la région trochantérique, entre les jumeaux.",["pelvis","femur","@gemellus_superior","@gemellus_inferior"]),
"obturator_externus":("Obturateur externe","Face externe de la région obturatrice du bassin","Contribue à la rotation latérale et à la stabilité de la hanche.","Muscle profond dont le tendon se dirige vers la fosse trochantérique.",["pelvis","femur","@obturator_internus","@quadratus_femoris"]),
"gemellus_superior":("Jumeau supérieur de la hanche","Région fessière profonde, au-dessus du tendon obturateur interne","Assiste la rotation latérale et la stabilisation de la hanche.","Petit muscle issu de la région de l'épine ischiatique, associé au tendon de l'obturateur interne.",["pelvis","femur","@obturator_internus","@gemellus_inferior"]),
"gemellus_inferior":("Jumeau inférieur de la hanche","Région fessière profonde, sous le tendon obturateur interne","Assiste la rotation latérale et la stabilisation de la hanche.","Petit muscle proche de la tubérosité ischiatique, associé à l'obturateur interne.",["pelvis","femur","@obturator_internus","@gemellus_superior"]),
"quadratus_femoris":("Carré fémoral","Région fessière profonde, sous les jumeaux","Rotation latérale de la hanche ; contribue à l'adduction.","Muscle court entre la tubérosité ischiatique et la région intertrochantérique postérieure.",["pelvis","femur","@gemellus_inferior","@obturator_externus"]),
"piriformis":("Piriforme","Face antérieure du sacrum et région fessière profonde","Rotation latérale de la hanche ; assiste l'abduction en flexion.","Repère profond qui traverse la grande ouverture sciatique en direction du grand trochanter.",["sacrum","pelvis","femur","@obturator_internus"]),
"tensor_fasciae_latae":("Tenseur du fascia lata","Partie antérolatérale de la hanche","Participe à la flexion et à l'abduction de la hanche, et à la tension du tractus ilio-tibial.","Petit muscle superficiel associé au fascia latéral de la cuisse.",["pelvis","femur","@gluteus_medius"]),
"sartorius":("Sartorius (couturier)","Loge antérieure de la cuisse, trajet oblique","Participe à la flexion de la hanche et du genou, à l'abduction et à la rotation latérale de la hanche.","Long muscle qui croise la cuisse et rejoint la partie médiale du tibia proximal.",["pelvis","femur","tibia","@gracilis"]),
"pectineus":("Pectiné","Partie supérieure de la loge médiale de la cuisse","Participe à l'adduction et à la flexion de la hanche.","Muscle court entre la région du pubis et le fémur proximal.",["pelvis","femur","@adductor_longus"]),
"adductor_brevis":("Court adducteur","Loge médiale profonde de la cuisse","Adduction de la hanche.","Situé en profondeur du long adducteur ; il relie le pubis au fémur.",["pelvis","femur","@adductor_longus","@adductor_magnus"]),
"adductor_longus":("Long adducteur","Loge médiale superficielle de la cuisse","Adduction de la hanche.","Muscle triangulaire qui se dirige du pubis vers la ligne âpre du fémur.",["pelvis","femur","@pectineus","@adductor_brevis"]),
"adductor_magnus":("Grand adducteur","Loge médiale profonde et postérieure de la cuisse","Adduction ; ses portions participent différemment à la flexion ou à l'extension de la hanche.","Muscle volumineux étendu entre le bassin et le fémur. La source est un ensemble non subdivisé.",["pelvis","femur","@adductor_brevis","hamstrings"]),
"gracilis":("Gracile","Bord médial superficiel de la cuisse","Adduction de la hanche et participation à la flexion du genou.","Muscle mince qui franchit hanche et genou et rejoint le tibia médial.",["pelvis","femur","tibia","@sartorius"]),
"tibialis_anterior":("Tibial antérieur","Loge antérieure de la jambe","Flexion dorsale de la cheville et inversion du pied.","Son tendon rejoint la région médiale du tarse et la base du premier métatarsien.",["tibia","tars_{side}_4","meta_foot_{side}_1","@tibialis_posterior"]),
"extensor_hallucis_longus":("Long extenseur de l'hallux","Loge antérieure profonde de la jambe","Extension du gros orteil et assistance à la flexion dorsale de la cheville.","Tendon dirigé vers la phalange distale de l'hallux.",["fibula","ph_foot_{side}_1_1","@extensor_hallucis_brevis","@flexor_hallucis_longus"]),
"extensor_digitorum_longus":("Long extenseur des orteils","Loge antérieure de la jambe","Étend les orteils II à V et contribue à la flexion dorsale de la cheville.","Ses tendons traversent la région antérieure de la cheville vers les orteils.",["tibia","fibula","@extensor_digitorum_brevis","@flexor_digitorum_longus"]),
"fibularis_tertius":("Troisième fibulaire","Partie distale de la loge antérieure de la jambe","Contribue à la flexion dorsale et à l'éversion du pied.","Petit muscle associé au groupe des extenseurs, dirigé vers la base du cinquième métatarsien ; sa présence varie.",["fibula","meta_foot_{side}_5","@extensor_digitorum_longus"]),
"fibularis_longus":("Long fibulaire","Loge latérale de la jambe","Éversion du pied ; aide à la flexion plantaire et au soutien de la voûte.","Son tendon contourne la malléole latérale puis traverse la plante vers le côté médial.",["fibula","tars_{side}_3","meta_foot_{side}_1","@fibularis_brevis"]),
"fibularis_brevis":("Court fibulaire","Loge latérale, sous une partie du long fibulaire","Éversion du pied et assistance à la flexion plantaire.","Son tendon se dirige vers la base du cinquième métatarsien.",["fibula","meta_foot_{side}_5","@fibularis_longus"]),
"soleus":("Soléaire","Loge postérieure superficielle, sous le gastrocnémien","Flexion plantaire de la cheville et participation au maintien de la posture.","Muscle du mollet associé aux gastrocnémiens dans le triceps sural, avec le tendon calcanéen.",["tibia","fibula","tars_{side}_1","gastrocnemius"]),
"plantaris":("Plantaire","Partie postérieure du genou et du mollet","Faible assistance à la flexion plantaire et à la flexion du genou.","Petit ventre musculaire prolongé par un tendon long ; sa présence et sa forme varient.",["femur","tars_{side}_1","gastrocnemius","@soleus"]),
"popliteus":("Poplité","Profondeur de la région postérieure du genou","Participe au déverrouillage de l'articulation du genou et à sa stabilité.","Muscle court entre la région condylaire latérale et la face postérieure du tibia.",["femur","tibia","hamstrings"]),
"flexor_hallucis_longus":("Long fléchisseur de l'hallux","Loge postérieure profonde de la jambe","Flexion du gros orteil et assistance à la flexion plantaire.","Tendon traversant la région médiale de la cheville vers la phalange distale du gros orteil.",["fibula","ph_foot_{side}_1_1","@flexor_hallucis_brevis","@extensor_hallucis_longus"]),
"flexor_digitorum_longus":("Long fléchisseur des orteils","Loge postérieure profonde de la jambe","Flexion des orteils II à V et contribution à la flexion plantaire.","Ses tendons traversent la plante du pied vers les phalanges distales.",["tibia","@flexor_digitorum_brevis","@quadratus_plantae","@extensor_digitorum_longus"]),
"tibialis_posterior":("Tibial postérieur","Loge postérieure profonde, entre les deux os de la jambe","Inversion et flexion plantaire du pied ; contribue au soutien de la voûte médiale.","Le tendon passe derrière la malléole médiale et rejoint plusieurs os du tarse.",["tibia","fibula","tars_{side}_2","@tibialis_anterior"]),
"abductor_hallucis":("Abducteur de l'hallux","Couche plantaire superficielle, bord médial du pied","Écarte et participe à la flexion du gros orteil.","Muscle superficiel entre le talon et la région de la phalange proximale de l'hallux.",["tars_{side}_1","ph_foot_{side}_1_0","@flexor_hallucis_brevis","@adductor_hallucis"]),
"flexor_digitorum_brevis":("Court fléchisseur des orteils","Couche plantaire superficielle, centre du pied","Fléchit surtout les articulations interphalangiennes proximales des orteils II à V.","Ses tendons se divisent pour laisser passer ceux du long fléchisseur.",["tars_{side}_1","@flexor_digitorum_longus","@quadratus_plantae"]),
"abductor_digiti_minimi_foot":("Abducteur du petit orteil","Couche plantaire superficielle, bord latéral du pied","Écarte et contribue à fléchir le cinquième orteil.","Muscle long du bord latéral de la plante.",["tars_{side}_1","ph_foot_{side}_5_0","@flexor_digiti_minimi_brevis_foot"]),
"flexor_digiti_minimi_brevis_foot":("Court fléchisseur du petit orteil","Région plantaire latérale, plus profonde","Participe à la flexion du cinquième orteil.","Muscle intrinsèque entre la région du cinquième métatarsien et la phalange proximale.",["meta_foot_{side}_5","ph_foot_{side}_5_0","@abductor_digiti_minimi_foot"]),
"flexor_hallucis_brevis":("Court fléchisseur de l'hallux","Couche plantaire profonde du premier rayon","Flexion métatarso-phalangienne du gros orteil.","Les deux chefs se dirigent vers la base de la phalange proximale, près des os sésamoïdes.",["meta_foot_{side}_1","ph_foot_{side}_1_0","@flexor_hallucis_longus","@abductor_hallucis"]),
"adductor_hallucis":("Adducteur de l'hallux","Couche plantaire profonde au niveau des métatarsiens","Rapproche le gros orteil de l'axe du deuxième orteil.","Les chefs oblique et transverse sont représentés ensemble.",["meta_foot_{side}_1","meta_foot_{side}_2","ph_foot_{side}_1_0","@abductor_hallucis"]),
"extensor_digitorum_brevis":("Court extenseur des orteils","Face dorsale du pied","Assiste l'extension des orteils II à IV.","Muscle intrinsèque dorsal, depuis le calcanéus vers les tendons extenseurs.",["tars_{side}_1","@extensor_digitorum_longus","@extensor_hallucis_brevis"]),
"extensor_hallucis_brevis":("Court extenseur de l'hallux","Face dorsale du pied, côté médial","Extension du gros orteil au niveau métatarso-phalangien.","Le muscle rejoint la phalange proximale de l'hallux.",["tars_{side}_1","ph_foot_{side}_1_0","@extensor_hallucis_longus"]),
"quadratus_plantae":("Carré plantaire","Deuxième couche plantaire","Assiste et réoriente la traction du long fléchisseur des orteils.","Muscle profond entre le calcanéus et les tendons fléchisseurs ; aussi appelé fléchisseur accessoire.",["tars_{side}_1","@flexor_digitorum_longus","@flexor_digitorum_brevis"]),
"dorsal_interossei_foot":("Interosseux dorsaux du pied (groupe)","Espaces entre les métatarsiens","Écartent les orteils selon l'axe du deuxième orteil et participent aux mouvements métatarso-phalangiens.","La source regroupe les interosseux dorsaux ; ils ne sont pas manipulables un par un.",["meta_foot_{side}_2","meta_foot_{side}_3","meta_foot_{side}_4","@plantar_interosseous_1","@plantar_interosseous_2","@plantar_interosseous_3"]),
}
# Source provides isolated lumbricals and plantar interossei, not grouped in V12.
for i in range(1,5):
    ordinal=["Premier","Deuxième","Troisième","Quatrième"][i-1]
    DEFS[f"lumbrical_foot_{i}"]=(f"{ordinal} lombrical du pied","Deuxième couche plantaire, entre les tendons fléchisseurs", "Participe à la flexion métatarso-phalangienne et à l'extension interphalangienne.",f"Le muscle se dirige vers le {i+1}e orteil depuis le groupe des tendons du long fléchisseur.",["@flexor_digitorum_longus",f"meta_foot_{{side}}_{i+1}",f"ph_foot_{{side}}_{i+1}_0"])
for i in range(1,4):
    ordinal=["Premier","Deuxième","Troisième"][i-1]
    DEFS[f"plantar_interosseous_{i}"]=(f"{ordinal} interosseux plantaire","Couche plantaire profonde, espaces inter-métatarsiens","Rapproche l'orteil de l'axe du deuxième orteil et aide à sa flexion métatarso-phalangienne.",f"Muscle du {i+2}e rayon du pied, représenté séparément dans la source.",[f"meta_foot_{{side}}_{i+2}",f"ph_foot_{{side}}_{i+2}_0","@dorsal_interossei_foot"])
ZONE_NAMES={"hip":"Bassin / hanche","thigh":"Cuisse","leg":"Jambe / genou","foot":"Pied"}
def enrich_v12(parts,expansions,part):
    receipt=json.loads((Path(__file__).resolve().parents[1]/"data/bodyparts3d_v12_sources.json").read_text())
    idx={p["id"]:p for p in parts}
    for side in ("droit","gauche"):
        idx[f"gluteus_{side}"]["muscle_zone"]="hip"
        idx[f"quadriceps_{side}"]["muscle_zone"]="thigh"
        idx[f"hamstrings_{side}"]["muscle_zone"]="thigh"
        idx[f"gastrocnemius_{side}"]["muscle_zone"]="leg"
    new_links={}
    for key,(title,loc,func,detail,links) in DEFS.items():
        for side in ("droit","gauche"):
            ident=f"muscle_{key}_{side}"
            ids=receipt["structures"][ident]
            zone=receipt["zones"][ident]
            part(ident,f"{title} · {side}","muscles",ZONE_NAMES[zone],loc+" · côté "+side,func,"Muscle strié squelettique ou groupe de muscles.",[],SOURCE,"both")
            p=parts[-1]
            p["source_required"]=True
            p["muscle_region"]="lower"
            p["muscle_zone"]=zone
            p["aliases"]=title+" "+key.replace("_"," ")+" "+" ".join(receipt["files"][i]["name"] for i in ids)
            if len(ids)>1:
                p["mesh_notes"]="Assemblage des "+str(len(ids))+" composants disponibles ; les chefs ne sont pas sélectionnables séparément."
            elif key=="dorsal_interossei_foot":
                p["mesh_notes"]="Groupe fourni par la source. Les interosseux dorsaux ne sont pas séparés."
            else:
                p["mesh_notes"]="Maillage indépendant de la structure identifiée dans BodyParts3D ; tendons et autres tissus ne sont pas des objets séparés."
            expansions[ident]=(SOURCE,detail)
            idx[ident]=p
            new_links[ident]=(side,links)
    assert set(new_links)==set(receipt["structures"])
    for ident,(side,links) in new_links.items():
        for value in links:
            if value.startswith("@"):target="muscle_"+value[1:]+"_"+side
            else:
                target=value.format(side=side)
                if target not in idx:target+="_"+side
            if target not in idx:raise ValueError(f"{ident}: lien absent {target}")
            for a,b in [(ident,target),(target,ident)]:
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]:idx[a]["related"].append(b)
