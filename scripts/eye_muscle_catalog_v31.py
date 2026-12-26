"""V31 : les six muscles qui font bouger chaque œil (atlas HuBMAP homme et femme)."""
EYE_MUSCLES="11-3-axial-muscles-of-the-head-neck-and-back"
RING="Il s'attache au fond de l'orbite, sur un anneau fibreux autour du nerf optique, puis sur la sclère."
NOTE="Le globe de l'application est plus grand que nature : le muscle de l'atlas HuBMAP a été élargi autour du globe et raccourci derrière lui."
# clé : nom, emplacement, rôle, structure, détail, couleur, muscles liés, autres noms
MUSCLES={
"rectus_superior":("Muscle droit supérieur","Au-dessus de l'œil","Tourne l'œil vers le haut.","Muscle en ruban. "+RING,"Il tourne aussi un peu l'œil vers le nez.\nIl est commandé par le nerf oculomoteur (nerf crânien III).","#4c918f",["rectus_inferior","oblique_inferior"],"grand droit superieur"),
"rectus_inferior":("Muscle droit inférieur","Sous l'œil","Tourne l'œil vers le bas.","Muscle en ruban. "+RING,"Il tourne aussi un peu l'œil vers le nez.\nIl est commandé par le nerf oculomoteur (nerf crânien III).","#5f9468",["rectus_superior","oblique_superior"],"grand droit inferieur"),
"rectus_medial":("Muscle droit médial","Du côté du nez","Tourne l'œil vers le nez.","Muscle en ruban. "+RING,"Les deux droits médiaux se contractent ensemble quand on regarde un objet proche : c'est la convergence.\nIl est commandé par le nerf oculomoteur (nerf crânien III).","#8564a0",["rectus_lateral"],"droit interne convergence strabisme"),
"rectus_lateral":("Muscle droit latéral","Du côté de la tempe","Tourne l'œil vers l'extérieur.","Muscle en ruban. "+RING,"Il a son propre nerf, le nerf abducens (nerf crânien VI). S'il est paralysé, l'œil dévie vers le nez.","#a99a3e",["rectus_medial"],"droit externe abducens strabisme"),
"oblique_superior":("Muscle oblique supérieur","En haut, du côté du nez","Fait pivoter l'œil sur lui-même et l'abaisse, surtout quand il regarde vers le nez.","Muscle long et fin. Son tendon passe dans une petite poulie fibreuse, la trochlée, puis revient en arrière vers la sclère.","C'est lui qui aide à regarder en bas, par exemple dans un escalier.\nIl a son propre nerf, le nerf trochléaire (nerf crânien IV). La trochlée n'est pas représentée.","#5b7fa8",["oblique_inferior","rectus_inferior"],"grand oblique trochlée poulie"),
"oblique_inferior":("Muscle oblique inférieur","Sous l'œil, en travers","Fait pivoter l'œil sur lui-même et l'élève, surtout quand il regarde vers le nez.","Muscle court. Il part de l'avant de l'orbite, près du nez, passe sous l'œil et rejoint la sclère du côté de la tempe.","C'est le seul des six qui ne part pas du fond de l'orbite.\nIl est commandé par le nerf oculomoteur (nerf crânien III).","#a5554f",["oblique_superior","rectus_superior"],"petit oblique"),
}

def enrich_v31(parts,expansions,part):
    idx={p["id"]:p for p in parts}; links=[]
    for side in ("droit","gauche"):
        for key,(name,place,role,structure,detail,color,related,aliases) in MUSCLES.items():
            ident=f"eye_muscle_{key}_{side}"
            part(ident,f"{name} · œil {side}","muscles","Tête",f"{place} · œil {side}",role,structure,[],EYE_MUSCLES,"both")
            p=parts[-1]; idx[ident]=p
            p.update(source_required=True,detail_only=True,study_group="eye_muscles",color=color,aliases=aliases+" muscle oculomoteur extra-oculaire œil oeil yeux orbite",mesh_notes=NOTE)
            expansions[ident]=(EYE_MUSCLES,detail)
            links+=[(ident,"eyeballs"),(ident,f"eye_sclera_{side}")]+[(ident,f"eye_muscle_{r}_{side}") for r in related]
        links.append((f"eye_muscle_rectus_medial_{side}",f"optic_nerve_{side}"))
    for a,b in links:
        for i,j in ((a,b),(b,a)):
            idx[i].setdefault("related",[])
            if j not in idx[i]["related"]: idx[i]["related"].append(j)
