"""V26 : intérieur du rein, six pièces par côté (atlas HuBMAP homme et femme)."""
KIDNEY="25-3-gross-anatomy-of-the-kidney"
FIT="Pièce de l'atlas HuBMAP ajustée à la forme du rein de l'application."
DOUBLE="L'uretère de BodyParts3D comprend aussi un bassinet et des calices, moins détaillés. Il est masqué quand cette pièce est sélectionnée."
# clé : nom, emplacement, rôle, structure, détail, couleur, pièces liées, autres noms, note
PIECES={
"cortex":("Cortex rénal","Couche externe du rein","Filtre le sang et commence à former l'urine.","Tissu granuleux, situé sous la capsule fibreuse du rein.","Il contient les glomérules, de petites pelotes de capillaires où le sang est filtré.\nLes deux reins en contiennent environ deux millions, avec de grandes différences d'une personne à l'autre.","#97483f",["columns","pyramids"],"corticale glomérule néphron filtration",""),
"columns":("Colonnes rénales","Entre les pyramides rénales","Laissent passer les vaisseaux jusqu'au cortex.","Prolongements du cortex vers le centre du rein.","Les artères et les veines interlobaires les parcourent.\nLa source les représente d'un seul tenant.","#b98270",["cortex","pyramids"],"colonnes de bertin",""),
"pyramids":("Pyramides rénales","Dans la médulla, la partie profonde du rein","Concentrent l'urine et la conduisent vers les calices.","Masses en forme de cône, dont la pointe, la papille, s'ouvre dans un petit calice.","Elles contiennent les anses des néphrons et les conduits collecteurs, qui leur donnent un aspect strié.\nLe nombre de pyramides varie selon les personnes.","#6d2331",["cortex","columns","minor_calyces"],"pyramides de malpighi médulla papille rénale","Les papilles sont comprises dans la pièce."),
"minor_calyces":("Petits calices","Autour des papilles rénales","Recueillent l'urine qui sort des pyramides.","Petites coupes à paroi mince, posées sur les papilles.","Plusieurs petits calices se réunissent pour former un grand calice.","#d3b04e",["pyramids","major_calyces"],"calices mineurs",DOUBLE),
"major_calyces":("Grands calices","Entre les petits calices et le bassinet","Conduisent l'urine vers le bassinet.","Conduits formés par la réunion des petits calices.","Leur paroi musculaire se contracte et pousse l'urine vers le bassinet.","#c07f2a",["minor_calyces","pelvis"],"calices majeurs",DOUBLE),
"pelvis":("Bassinet","Près du hile, à l'entrée du rein","Rassemble l'urine et la dirige vers l'uretère.","Entonnoir formé par la réunion des grands calices.","Un calcul qui bloque l'écoulement à sa sortie peut provoquer une colique néphrétique.\nOn l'appelle aussi pelvis rénal, à ne pas confondre avec le bassin osseux.","#d9c67f",["major_calyces","ureter"],"pelvis rénal calcul colique néphrétique",DOUBLE),
}

def enrich_v26(parts,expansions,part):
    idx={p["id"]:p for p in parts}
    links=[]
    for key,(name,place,role,structure,detail,color,related,aliases,note) in PIECES.items():
        for side in ("droit","gauche"):
            ident=f"kidney_{key}_{side}"
            part(ident,f"{name} · rein {side}","urinary","Abdomen",f"{place} · rein {side}",role,structure,[],KIDNEY,"both")
            p=parts[-1]; idx[ident]=p
            p.update(source_required=True,detail_only=True,study_group="kidney",color=color,aliases=aliases+" rein rénal",mesh_notes=(FIT+" "+note).strip())
            expansions[ident]=(KIDNEY,detail)
            links+=[(ident,f"ureter_{side}" if r=="ureter" else f"kidney_{r}_{side}") for r in related]+[(f"kidney_{side}",ident)]
    for a,b in links:
        for i,j in ((a,b),(b,a)):
            idx[i].setdefault("related",[])
            if j not in idx[i]["related"]: idx[i]["related"].append(j)
