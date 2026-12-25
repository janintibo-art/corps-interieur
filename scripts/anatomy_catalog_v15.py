"""Original introductory French fiches V15: deep neck, remaining facial muscles, permanent teeth."""
import json
from pathlib import Path
SOURCE="11-3-axial-muscles-of-the-head-neck-and-back"
TEETH_SOURCE="23-3-the-mouth-pharynx-and-esophagus"
# key: (nom, localisation, fonction, détail, liens) ; « @ » désigne un muscle du même côté.
DEFS={
"rectus_capitis_posterior_major":("Grand droit postérieur de la tête","Région sous-occipitale, de l'axis à l'occipital","Étend la tête et la tourne du même côté.","Relie le processus épineux de l'axis à la partie latérale de la ligne nucale inférieure de l'occipital. Il forme avec les deux obliques le triangle sous-occipital.",["c2","occipital","@rectus_capitis_posterior_minor","@obliquus_capitis_inferior"]),
"rectus_capitis_posterior_minor":("Petit droit postérieur de la tête","Région sous-occipitale, de l'atlas à l'occipital","Participe à l'extension de la tête.","Court muscle proche du plan médian, tendu du tubercule postérieur de l'atlas à la partie médiale de la ligne nucale inférieure.",["c1","occipital","@rectus_capitis_posterior_major"]),
"obliquus_capitis_superior":("Oblique supérieur de la tête","Région sous-occipitale latérale, de l'atlas à l'occipital","Étend la tête et l'incline du même côté.","Monte du processus transverse de l'atlas vers l'os occipital, entre les lignes nucales supérieure et inférieure.",["c1","occipital","@obliquus_capitis_inferior"]),
"obliquus_capitis_inferior":("Oblique inférieur de la tête","Région sous-occipitale, de l'axis à l'atlas","Tourne la tête du même côté en faisant pivoter l'atlas.","Relie le processus épineux de l'axis au processus transverse de l'atlas. C'est le seul des quatre muscles sous-occipitaux qui ne s'insère pas sur le crâne.",["c1","c2","@rectus_capitis_posterior_major","@obliquus_capitis_superior"]),
"rectus_capitis_anterior":("Droit antérieur de la tête","Plan profond, devant l'articulation entre crâne et atlas","Fléchit la tête et stabilise l'articulation atlanto-occipitale.","Court muscle tendu de la masse latérale de l'atlas à la partie basilaire de l'os occipital, en arrière du long de la tête.",["c1","occipital","@longus_capitis","@rectus_capitis_lateralis"]),
"rectus_capitis_lateralis":("Droit latéral de la tête","Plan profond, entre atlas et base du crâne","Incline la tête du même côté et stabilise l'articulation atlanto-occipitale.","Relie le processus transverse de l'atlas au processus jugulaire de l'os occipital.",["c1","occipital","@rectus_capitis_anterior"]),
"temporoparietalis":("Temporo-pariétal","Côté du cuir chevelu, au-dessus de l'oreille","Tend le cuir chevelu et participe faiblement aux mouvements de l'oreille.","Lame mince et variable, reliée à l'aponévrose épicrânienne.",["temporal","parietal","@frontalis"]),
"procerus":("Procérus","Racine du nez, entre les sourcils","Abaisse la peau entre les sourcils et forme des rides horizontales à la racine du nez.","Petit faisceau vertical en continuité avec la partie basse du ventre frontal.",["nasal","@frontalis","@corrugator_supercilii"]),
"corrugator_supercilii":("Corrugateur du sourcil","Sous l'extrémité interne du sourcil","Rapproche les sourcils et crée les rides verticales du froncement.","Muscle profond, recouvert par le frontal et l'orbiculaire de l'œil.",["frontal","@orbicularis_oculi","@procerus"]),
"depressor_septi_nasi":("Abaisseur du septum nasal","Sous la cloison du nez, au-dessus de la lèvre supérieure","Tire la cloison nasale vers le bas.","Petit muscle tendu du maxillaire, au-dessus des incisives, à la partie mobile de la cloison nasale.",["maxilla","@nasalis","muscle_orbicularis_oris"]),
}
ZONE_NAMES={"face":"Visage · expression","neck":"Cou musculaire"}
# Rang depuis le milieu : (nom, fonction, structure).
TEETH={
1:("Incisive centrale","Coupe les aliments.","Couronne aplatie à bord tranchant, généralement une seule racine."),
2:("Incisive latérale","Coupe les aliments, à côté de l'incisive centrale.","Couronne aplatie à bord tranchant, généralement une seule racine."),
3:("Canine","Déchire les aliments.","Couronne pointue à une cuspide, généralement une seule racine, longue."),
4:("Première prémolaire","Écrase et déchire les aliments.","Couronne portant habituellement deux cuspides."),
5:("Deuxième prémolaire","Écrase les aliments.","Couronne portant habituellement deux ou trois cuspides, le plus souvent une seule racine."),
6:("Première molaire","Broie les aliments.","Large couronne à plusieurs cuspides."),
7:("Deuxième molaire","Broie les aliments.","Large couronne à plusieurs cuspides."),
}
ROOTS={(True,4):"Elle possède souvent deux racines.",(False,4):"Elle possède le plus souvent une seule racine.",
(True,6):"Elle possède habituellement trois racines.",(True,7):"Elle possède habituellement trois racines.",
(False,6):"Elle possède habituellement deux racines.",(False,7):"Elle possède habituellement deux racines."}

def tooth_detail(number):
    quadrant,rank=divmod(number,10)
    upper=quadrant<3
    text=f"Numérotation : dent {number} dans la notation internationale (quadrant {quadrant}, rang {rank} depuis le milieu)."
    if (upper,rank) in ROOTS: text+="\nRacines : "+ROOTS[(upper,rank)]
    return text+"\nOrganisation : l'émail recouvre la couronne, la dentine forme l'essentiel de la dent et entoure la pulpe, où passent vaisseaux et nerfs. La racine est fixée dans l'alvéole de l'os par le ligament parodontal."

def enrich_v15(parts,expansions,part):
    receipt=json.loads((Path(__file__).resolve().parents[1]/"data/bodyparts3d_v15_sources.json").read_text())
    idx={p["id"]:p for p in parts}
    links={}
    def names(ident): return " ".join(receipt["files"][i]["name"] for i in receipt["structures"][ident])
    for key,(title,loc,func,detail,related) in DEFS.items():
        for side in ("droit","gauche"):
            ident=f"muscle_{key}_{side}"
            zone=receipt["zones"][ident]
            part(ident,f"{title} · {side}","muscles",ZONE_NAMES[zone],loc+" · côté "+side,func,"Muscle strié squelettique ou groupe de muscles.",[],SOURCE,"both")
            p=parts[-1]
            p.update(source_required=True,muscle_region="trunk" if zone=="neck" else "head",muscle_zone=zone,aliases=title+" "+key.replace("_"," ")+" "+names(ident),mesh_notes="Maillage indépendant de la structure identifiée dans BodyParts3D ; les tendons ne sont pas isolés.")
            expansions[ident]=(SOURCE,detail)
            idx[ident]=p
            links[ident]=["muscle_"+v[1:]+"_"+side if v.startswith("@") else v if v in idx else v+"_"+side for v in related]
    for quadrant,(arch,side) in {1:("supérieure","droite"),2:("supérieure","gauche"),3:("inférieure","gauche"),4:("inférieure","droite")}.items():
        for rank,(title,func,structure) in TEETH.items():
            number=quadrant*10+rank
            ident=f"tooth_{number}"
            part(ident,f"{title} {arch} {side} ({number})","digestive","Tête · dents",f"Arcade dentaire {arch}, côté {'droit' if side=='droite' else 'gauche'}",func,structure,[],TEETH_SOURCE,"both")
            p=parts[-1]
            p.update(source_required=True,study_group="teeth",aliases=f"dent {number} "+names(ident),mesh_notes="Dent permanente entière ; l'émail, la dentine et la pulpe ne sont pas séparés. Les troisièmes molaires (dents de sagesse) sont absentes de la source.")
            expansions[ident]=(TEETH_SOURCE,tooth_detail(number))
            idx[ident]=p
            related=["mandible" if quadrant>2 else "maxilla_droit" if quadrant==1 else "maxilla_gauche"]
            if rank<7: related.append(f"tooth_{number+1}")
            if quadrant<3: related.append(f"tooth_{(5-quadrant)*10+rank}")
            links[ident]=related
    for a,b in ((11,21),(41,31)): links[f"tooth_{a}"].append(f"tooth_{b}")
    assert set(links)==set(receipt["structures"])
    for ident,targets in links.items():
        for target in targets:
            assert target in idx,(ident,target)
            for a,b in ((ident,target),(target,ident)):
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]: idx[a]["related"].append(b)
