"""Original introductory French fiches for head and neck; source-required meshes."""
import json
from pathlib import Path
SOURCE="11-3-axial-muscles-of-the-head-neck-and-back"
DEFS={
"frontalis":("Frontal, ventre frontal de l’occipitofrontal","Sous la peau du front","Soulève les sourcils et plisse le front.","Ventre frontal de l’occipitofrontal, relié au cuir chevelu par l’aponévrose épicrânienne.",["frontal","@occipitalis","@orbicularis_oculi"]),
"occipitalis":("Occipital, ventre occipital de l’occipitofrontal","Arrière du cuir chevelu","Tire le cuir chevelu vers l’arrière.","Ventre postérieur associé à l’aponévrose épicrânienne.",["occipital","@frontalis"]),
"orbicularis_oculi":("Orbiculaire de l’œil","Autour de l’ouverture des paupières","Ferme les paupières, avec des actions différentes selon ses portions.","Portions orbitaire et palpébrale assemblées ; la portion lacrymale n’est pas individualisée.",["frontal","zygomatic","@frontalis"]),
"levator_labii_superioris_alaeque_nasi":("Élévateur de la lèvre supérieure et de l’aile du nez","Bord latéral du nez","Soulève la lèvre supérieure et contribue à dilater la narine.","Muscle étroit près du processus frontal du maxillaire.",["maxilla","@nasalis","@levator_labii_superioris"]),
"levator_labii_superioris":("Élévateur de la lèvre supérieure","Entre l’orbite et la lèvre supérieure","Soulève et éverse la lèvre supérieure.","Faisceaux descendant de la région infraorbitaire.",["maxilla","@zygomaticus_minor"]),
"zygomaticus_major":("Grand zygomatique","De la pommette à la commissure labiale","Tire la commissure vers le haut et le côté lors du sourire.","Muscle oblique superficiel de la joue.",["zygomatic","@zygomaticus_minor","muscle_orbicularis_oris"]),
"zygomaticus_minor":("Petit zygomatique","Joue supérieure, près du grand zygomatique","Soulève la lèvre supérieure.","Muscle oblique plus médial que le grand zygomatique.",["zygomatic","@zygomaticus_major"]),
"depressor_labii_inferioris":("Abaisseur de la lèvre inférieure","Sous la lèvre inférieure, près du menton","Abaisse la lèvre inférieure.","Muscle de la région antérieure mandibulaire.",["mandible","@mentalis","@depressor_anguli_oris"]),
"levator_anguli_oris":("Élévateur de l’angle de la bouche","Plan profond de la joue, près du maxillaire","Soulève la commissure labiale.","S’enfonce sous plusieurs muscles superficiels de la lèvre supérieure.",["maxilla","@zygomaticus_major"]),
"mentalis":("Mentonnier","Région médiane du menton","Soulève et projette la lèvre inférieure, plisse la peau du menton.","Petit muscle de la région incisive mandibulaire.",["mandible","@depressor_labii_inferioris"]),
"depressor_anguli_oris":("Abaisseur de l’angle de la bouche","Bord inférieur de la mandibule vers la commissure","Abaisse la commissure labiale.","Muscle triangulaire superficiel de la partie inférieure de la face.",["mandible","@levator_anguli_oris"]),
"buccinator":("Buccinateur","Plan musculaire de la joue","Comprime la joue et aide à maintenir les aliments entre les dents.","Muscle de la paroi de la cavité buccale, associé aux fibres de l’orbiculaire de la bouche.",["mandible","maxilla","muscle_orbicularis_oris"]),
"risorius":("Risorius","Partie latérale de la commissure labiale","Tire la commissure latéralement.","Faisceau mince et variable de la joue.",["@masseter","muscle_orbicularis_oris"]),
"nasalis":("Nasal","Sous la peau du nez","Participe aux modifications de l’ouverture des narines.","Le maillage correspond au muscle nasal fourni par la source.",["nasal","maxilla","@levator_labii_superioris_alaeque_nasi"]),
"masseter":("Masséter","Face externe de la branche mandibulaire","Élève la mandibule lors de la fermeture de la bouche.","Les portions profonde et superficielle sont réunies ; pas de mouvement animé des articulations.",["mandible","zygomatic","@temporalis"]),
"temporalis":("Temporal","Fosse temporale du crâne","Élève la mandibule ; les fibres postérieures participent à sa rétraction.","Muscle en éventail rejoignant le processus coronoïde de la mandibule.",["temporal","mandible","@masseter"]),
"medial_pterygoid":("Ptérygoïdien médial","Face interne de la branche mandibulaire","Élève la mandibule et contribue à ses mouvements latéraux et à la propulsion.","Muscle profond de la mastication, en dedans de la mandibule.",["mandible","sphenoid","@lateral_pterygoid"]),
"lateral_pterygoid":("Ptérygoïdien latéral","Région infratemporale profonde","Participe à la propulsion et aux mouvements latéraux de la mandibule, ainsi qu’à l’ouverture coordonnée.","Chefs supérieur et inférieur assemblés.",["sphenoid","mandible","@medial_pterygoid"]),
"scalenus_posterior":("Scalène postérieur","Plan latéral profond du cou","Incline le cou et participe à l’élévation de la deuxième côte.","Faisceau postérieur du groupe scalène.",["c5","c6","@scalenus_medius"]),
"scalenus_medius":("Scalène moyen","Plan latéral cervical, en arrière du scalène antérieur","Inclinaison cervicale et élévation de la première côte.","Faisceau volumineux du groupe scalène.",["c4","c6","@scalenus_anterior","@scalenus_posterior"]),
"scalenus_anterior":("Scalène antérieur","Plan profond du cou, devant le scalène moyen","Inclinaison et flexion cervicales ; élève la première côte.","Relie les processus transverses cervicaux à la première côte.",["c3","c6","@scalenus_medius"]),
"platysma":("Platysma","Plan superficiel sous la peau du cou","Tend la peau du cou et contribue à l’abaissement de la lèvre inférieure ou de la mandibule.","Lame musculaire mince reliant le haut du thorax à la région de la mandibule.",["mandible","@depressor_anguli_oris"]),
"sternohyoid":("Sterno-hyoïdien","Plan antérieur du cou, sous l’os hyoïde","Abaisse l’os hyoïde après son élévation.","Muscle infra-hyoïdien allongé vers le sternum.",["sternum","hyoid","@omohyoid"]),
"omohyoid":("Omo-hyoïdien","Cou antérolatéral, entre scapula et hyoïde","Abaisse et stabilise l’os hyoïde.","Muscle infra-hyoïdien à deux ventres, fourni dans la source comme une structure.",["scapula","hyoid","@sternohyoid"]),
"sternothyroid":("Sterno-thyroïdien","Plan antérieur profond, sous le sterno-hyoïdien","Abaisse le larynx.","Relie le sternum au cartilage thyroïde ; cartilage thyroïde accessible séparément.",["sternum","laryngeal_cartilage","@thyrohyoid"]),
"thyrohyoid":("Thyro-hyoïdien","Entre cartilage thyroïde du larynx et hyoïde","Abaisse l’hyoïde ou élève le larynx selon le point fixe.","Court muscle infra-hyoïdien.",["hyoid","laryngeal_cartilage","@sternothyroid"]),
"digastric":("Digastrique","Région sous-mandibulaire","Élève l’hyoïde et participe à l’ouverture mandibulaire lorsque l’hyoïde est fixé.","Ventres antérieur et postérieur assemblés ; le tendon intermédiaire n’est pas isolé.",["mandible","hyoid","@mylohyoid"]),
"mylohyoid":("Mylo-hyoïdien","Plancher de la bouche","Élève le plancher buccal et l’os hyoïde.","Les muscles droit et gauche constituent un plan sous la langue.",["mandible","hyoid","@geniohyoid"]),
"geniohyoid":("Génio-hyoïdien","Au-dessus du mylo-hyoïdien, sous la langue","Attire l’hyoïde en avant et vers le haut.","Muscle allongé entre la région du menton et l’hyoïde.",["mandible","hyoid","@mylohyoid"]),
"stylohyoid":("Stylo-hyoïdien","Cou supérieur, près du ventre postérieur du digastrique","Élève et rétracte l’hyoïde.","Relie le processus styloïde de l’os temporal à l’hyoïde.",["temporal","hyoid","@digastric"]),
"orbicularis_oris":("Orbiculaire de la bouche","Autour de l’ouverture labiale","Ferme et projette les lèvres.","Maillage unique autour de la bouche ; les réseaux de fibres et portions ne sont pas séparés.",["mandible"]),
}
ZONE_NAMES={"face":"Visage · expression","jaw":"Tête · mastication","neck":"Cou musculaire"}
def enrich_v14(parts,expansions,part):
    receipt=json.loads((Path(__file__).resolve().parents[1]/"data/bodyparts3d_v14_sources.json").read_text())
    idx={p["id"]:p for p in parts}
    new_links={}
    for key,(title,loc,func,detail,links) in DEFS.items():
        for side in ([""] if key=="orbicularis_oris" else ["droit","gauche"]):
            ident=f"muscle_{key}"+("_"+side if side else "")
            ids=receipt["structures"][ident]
            zone=receipt["zones"][ident]
            part(ident,title+(" · "+side if side else ""),"muscles",ZONE_NAMES[zone],loc+(" · côté "+side if side else ""),func,"Muscle strié squelettique ou groupe de muscles.",[],SOURCE,"both")
            p=parts[-1]
            p.update(source_required=True,muscle_region="trunk" if zone=="neck" else "head",muscle_zone=zone,aliases=title+" "+key.replace("_"," ")+" "+" ".join(receipt["files"][i]["name"] for i in ids))
            p["mesh_notes"]="Assemblage des composants disponibles ; les portions ne sont pas sélectionnables séparément." if len(ids)>1 else "Maillage indépendant de la structure identifiée dans BodyParts3D ; les tendons ne sont pas isolés."
            expansions[ident]=(SOURCE,detail)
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
