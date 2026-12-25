"""V17 : fiches propres au corps féminin (seins, trompes, vagin)."""
BOOK="27-2-anatomy-and-physiology-of-the-ovarian-reproductive-system"

def enrich_v17(parts,expansions,part):
    idx={p["id"]:p for p in parts}
    links={"uterus":["uterine_tube_droit","uterine_tube_gauche","vagina"],"vagina":["bladder","rectum_organ"]}
    def add(ident,name,place,loc,func,structure,detail,aliases):
        part(ident,name,"reproductive",place,loc,func,structure,[],BOOK,"female")
        parts[-1].update(source_required=True,aliases=aliases)
        idx[ident]=parts[-1]; expansions[ident]=(BOOK,detail)
    for side in ("droit","gauche"):
        fem="droite" if side=="droit" else "gauche"
        add("mammary_gland_"+side,"Glande mammaire "+fem,"Thorax","Dans le sein, devant le muscle grand pectoral, côté "+side,
            "Produit le lait après une grossesse.","Lobes glandulaires, conduits et sinus lactifères, mamelon et aréole.",
            "Chaque lobe est drainé par un conduit lactifère qui s'ouvre au mamelon. Le volume du sein dépend surtout du tissu graisseux, qui n'est pas représenté ici.","sein mamelon lait allaitement")
        add("uterine_tube_"+side,"Trompe utérine "+fem,"Bassin","Entre l'utérus et l'ovaire, côté "+side,
            "Conduit l'ovocyte vers l'utérus ; la fécondation y a habituellement lieu.","Isthme, ampoule et infundibulum bordé de franges.",
            "Les franges recueillent l'ovocyte libéré par l'ovaire. Les cils de la muqueuse et les contractions de la paroi le font avancer vers l'utérus.","trompe de Fallope fécondation")
        links["uterine_tube_"+side]=["ovary_"+side]
        links["mammary_gland_"+side]=["pectoralis_"+side]
    add("vagina","Vagin","Bassin","Entre le col de l'utérus et la vulve, derrière la vessie et devant le rectum",
        "Reçoit le pénis lors d'un rapport, laisse passer les règles et le bébé lors de l'accouchement.","Conduit musculaire et élastique tapissé d'une muqueuse plissée.",
        "Sa paroi s'étire puis reprend sa forme. Le col de l'utérus fait saillie dans sa partie haute.","conduit génital")
    for ident,targets in links.items():
        for target in targets:
            assert target in idx,(ident,target)
            for a,b in ((ident,target),(target,ident)):
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]: idx[a]["related"].append(b)
