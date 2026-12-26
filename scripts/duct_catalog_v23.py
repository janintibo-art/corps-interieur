"""V23 : conduits déférents et éjaculateurs, zones de la prostate (atlas HuBMAP masculin)."""
REPRO="27-1-anatomy-and-physiology-of-the-testicular-reproductive-system"
ZONES={
"prostate_peripheral_zone":("Zone périphérique de la prostate","Arrière, côtés et bas de la prostate","Produit une partie du liquide séminal.","La plus grande zone : environ 70 % du tissu glandulaire chez le jeune adulte.","Proche du rectum, c'est la zone que l'on palpe au toucher rectal. La plupart des cancers de la prostate y commencent.","#d887a8",["rectum_organ"]),
"prostate_central_zone":("Zone centrale de la prostate","Base de la prostate, autour des canaux éjaculateurs","Produit une partie du liquide séminal.","Environ un quart du tissu glandulaire chez le jeune adulte.","Elle entoure les canaux éjaculateurs, entre la vessie et la zone périphérique.","#8fb3dd",["ejaculatory_duct_droit","ejaculatory_duct_gauche"]),
"prostate_transition_zone":("Zone de transition de la prostate","De chaque côté de l'urètre, au cœur de la prostate","Produit une partie du liquide séminal.","Petite chez le jeune adulte : environ 5 % du tissu glandulaire.","Elle grossit souvent avec l'âge. Cette augmentation bénigne peut serrer l'urètre et gêner la miction.","#e0b972",["urethra_male"]),
}
FRONT=" L'avant de la prostate est surtout fait de muscle et de tissu fibreux ; il n'est pas représenté dans cette région."

def enrich_v23(parts,expansions,part):
    idx={p["id"]:p for p in parts}; links={}
    def add(ident,name,loc,func,structure,detail,related,aliases,**extra):
        part(ident,name,"reproductive","Bassin",loc,func,structure,[],REPRO,"male")
        parts[-1].update(source_required=True,aliases=aliases,**extra)
        expansions[ident]=(REPRO,detail); idx[ident]=parts[-1]; links[ident]=related
    for side in ("droit","gauche"):
        add(f"vas_deferens_{side}",f"Conduit déférent {side}",f"De l'épididyme à l'arrière de la vessie, côté {side}","Transporte les spermatozoïdes de l'épididyme vers la prostate.","Tube musculaire étroit, d'une trentaine de centimètres de long et de 2 à 3 mm de diamètre.",
            "Trajet : il monte depuis le testicule, passe par le canal inguinal au niveau de l'aine, contourne la vessie, puis s'élargit en ampoule près de la vésicule séminale.\nC'est ce conduit que l'on coupe ou que l'on ferme lors d'une vasectomie.",
            [f"epididymis_{side}",f"seminal_vesicle_{side}",f"ejaculatory_duct_{side}",f"ligament_inguinal_{side}","bladder"],"canal déférent vas deferens vasectomie spermatozoides")
        add(f"ejaculatory_duct_{side}",f"Canal éjaculateur {side}",f"Dans la prostate, côté {side}, jusqu'à l'urètre","Conduit les spermatozoïdes et le liquide de la vésicule séminale vers l'urètre.","Conduit court, d'environ 2 cm.",
            "Il naît de la réunion du conduit déférent et du conduit de la vésicule séminale, puis traverse la zone centrale de la prostate.",
            [f"vas_deferens_{side}",f"seminal_vesicle_{side}","prostate","urethra_male"],"conduit éjaculateur ejaculatory duct",detail_only=True,study_group="prostate",color="#88c7a2")
    for ident,(name,loc,func,structure,detail,color,related) in ZONES.items():
        add(ident,name,loc,func,structure,detail+FRONT,["prostate",*related],"zone prostatique mcneal "+ident.split("_")[1],detail_only=True,study_group="prostate",color=color)
    for ident,targets in links.items():
        for target in targets:
            for a,b in ((ident,target),(target,ident)):
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]: idx[a]["related"].append(b)
