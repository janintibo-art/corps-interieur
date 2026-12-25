"""V18 : disques intervertébraux, cartilages costaux et muscles de la respiration."""
import json
from pathlib import Path
SPINE="7-3-the-vertebral-column"
CAGE="7-4-the-thoracic-cage"
MUSCLES="11-4-axial-muscles-of-the-abdominal-wall-and-thorax"
VERTEBRAE=[f"c{i}" for i in range(2,8)]+[f"t{i}" for i in range(1,13)]+[f"l{i}" for i in range(1,6)]+["sacrum"]
PLACE={"c":"Cou","t":"Thorax","l":"Abdomen"}
# clé : nom, emplacement, rôle, structure, détail, liens
BREATHING={
"external_intercostal":("Intercostaux externes","Entre les côtes, plan superficiel","Élèvent les côtes à l'inspiration.","Onze lames obliques vers le bas et l'avant.","Ils s'arrêtent en avant près des cartilages costaux, où une membrane les prolonge.",["@internal_intercostal"]),
"internal_intercostal":("Intercostaux internes","Entre les côtes, sous les intercostaux externes","Abaissent les côtes, surtout lors d'une expiration forcée.","Onze lames obliques vers le bas et l'arrière.","Leurs fibres croisent celles des intercostaux externes. La partie placée entre les cartilages participe plutôt à l'inspiration.",["@external_intercostal","@innermost_intercostal"]),
"innermost_intercostal":("Intercostaux intimes","Face profonde des espaces intercostaux","Agissent avec les intercostaux internes.","Lames minces, orientées comme les intercostaux internes.","Les vaisseaux et le nerf intercostaux passent entre ce plan et celui des intercostaux internes.",["@internal_intercostal"]),
"transversus_thoracis":("Transverse du thorax","Face profonde du sternum et des cartilages costaux","Abaisse les cartilages costaux à l'expiration.","Digitations en éventail partant du bas du sternum.","Il tapisse la paroi antérieure du thorax, devant le péricarde.",["sternum","costal_cartilage_3_","costal_cartilage_4_","costal_cartilage_5_"]),
"levatores_costarum":("Élévateurs des côtes","Arrière du thorax, des vertèbres aux côtes","Participent à l'élévation des côtes.","Douze petits muscles, avec des faisceaux courts et longs.","Chacun descend d'un processus transverse vers la côte située au-dessous.",["c7","t6","@external_intercostal"]),
}

def enrich_v18(parts,expansions,part):
    receipt=json.loads((Path(__file__).resolve().parents[1]/"data/bodyparts3d_v18_sources.json").read_text())
    idx={p["id"]:p for p in parts}; links={}
    def add(ident,name,system,region,loc,func,structure,detail,source,related,**extra):
        part(ident,name,system,region,loc,func,structure,[],source,"both")
        p=parts[-1]
        p.update(source_required=True,mesh_notes="Maillage indépendant de la structure identifiée dans BodyParts3D.",**extra)
        p["aliases"]=extra.get("aliases","")+" "+" ".join(receipt["files"][i]["name"] for i in receipt["structures"][ident])
        expansions[ident]=(source,detail); idx[ident]=p; links[ident]=related
    for upper,lower in zip(VERTEBRAE,VERTEBRAE[1:]):
        low="S1" if lower=="sacrum" else lower.upper()
        detail="L'anneau de fibrocartilage entoure un noyau gélatineux riche en eau. Le disque n'a presque pas de vaisseaux : il se nourrit surtout à travers les plateaux des vertèbres."
        if upper in ("l4","l5"): detail+=" C'est l'un des deux étages où les hernies discales lombaires sont les plus fréquentes."
        add("disc_"+upper,f"Disque intervertébral {upper.upper()}-{low}","skeleton",PLACE[upper[0]],f"Entre {upper.upper()} et {low}","Amortit les charges et permet de petits mouvements entre les vertèbres.","Anneau fibreux et noyau pulpeux, réunis ici en une seule pièce.",detail,SPINE,[upper,lower],cartilage=True,color="#4f93b5",aliases="disque colonne rachis hernie")
    for side,rib in (("droit","droite"),("gauche","gauche")):
        for n in range(1,8):
            loc="à la première côte" if n==1 else f"à la côte {n}"
            detail="Il s'unit au manubrium par une articulation presque immobile." if n==1 else "Il s'articule avec le sternum." 
            add(f"costal_cartilage_{n}_{side}",f"Cartilage costal {n} {side}","skeleton","Thorax",f"Relie le sternum {loc}, côté {side}","Donne de la souplesse à la cage thoracique pendant la respiration.","Cartilage hyalin prolongeant la côte.",detail+" Les cartilages costaux tendent à se calcifier avec l'âge.",CAGE,["sternum",f"rib_{n}_{rib}"],cartilage=True,color="#6aa9bd",aliases="cage thoracique")
        add(f"costal_cartilage_8_10_{side}",f"Cartilages costaux 8 à 10 {side}s" if side=="droit" else "Cartilages costaux 8 à 10 gauches","skeleton","Thorax",f"Bord inférieur de la cage thoracique, côté {side}","Relient les côtes 8 à 10 au sternum par l'intermédiaire du cartilage 7.","Cartilages hyalins réunis en une seule pièce dans la source.","Ils forment avec le cartilage 7 le rebord costal, que l'on peut suivre du doigt sous la peau.",CAGE,[f"costal_cartilage_7_{side}"]+[f"rib_{n}_{rib}" for n in (8,9,10)],cartilage=True,color="#6aa9bd",aliases="rebord costal cage thoracique")
        for key,(name,loc,func,structure,detail,related) in BREATHING.items():
            ident=f"muscle_{key}_{side}"
            target=[("muscle_"+v[1:]+"_"+side) if v[0]=="@" else v+side if v.endswith("_") else v for v in related]
            if "intercostal" in key: target+=[f"rib_{n}_{rib}" for n in (5,6)]
            add(ident,f"{name} · {side}","muscles","Thorax musculaire",loc+" · côté "+side,func,structure,detail,MUSCLES,target,muscle_region="trunk",muscle_zone="chest",breathing=True,aliases="respiration inspiration expiration")
            if "intercostal" in key: idx[ident]["mesh_notes"]="Les muscles des onze espaces intercostaux de ce côté forment une seule pièce. La source réunit les deux côtés dans un même fichier, séparé ici au milieu du corps."
            if key=="levatores_costarum": idx[ident]["mesh_notes"]="Faisceaux courts et longs assemblés ; les muscles ne sont pas sélectionnables un par un."
    add("muscle_diaphragm","Diaphragme","muscles","Thorax musculaire","Entre le thorax et l'abdomen","Principal muscle de l'inspiration.","Coupole musculaire autour d'un centre tendineux.",
        "En se contractant il s'abaisse et agrandit le thorax : l'air entre dans les poumons. Il laisse passer l'œsophage, l'aorte et la veine cave inférieure.",MUSCLES,
        ["esophagus","aorta","vena_cava","lung_droit","lung_gauche","liver","sternum","l1"],muscle_region="trunk",muscle_zone="chest",breathing=True,aliases="respiration hoquet inspiration coupole")
    assert set(links)==set(receipt["structures"])
    for ident,targets in links.items():
        for target in targets:
            assert target in idx,(ident,target)
            for a,b in ((ident,target),(target,ident)):
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]: idx[a]["related"].append(b)
