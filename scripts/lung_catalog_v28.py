"""V28 : lobes et segments des poumons, bronches par lobe."""
LUNG="22-2-the-lungs"
AIRWAY="22-1-organs-and-structures-of-the-respiratory-system"
LOBES={
"upper":("Lobe supérieur","En haut et en avant du poumon","À droite, la fissure horizontale le sépare du lobe moyen et la fissure oblique du lobe inférieur. À gauche, il n'y a que la fissure oblique, et le lobe supérieur comprend une languette, la lingula.","#9d6e6c"),
"middle":("Lobe moyen","En avant, entre la fissure horizontale et la fissure oblique","Seul le poumon droit a un lobe moyen. À gauche, la lingula occupe à peu près la même place.","#a8906f"),
"lower":("Lobe inférieur","En bas et en arrière du poumon, sur le diaphragme","Il occupe presque toute la face arrière du poumon. C'est pourquoi on écoute surtout ce lobe dans le bas du dos.","#78637a"),
}
# clé : numéro, nom, emplacement, couleur, lobe à droite, lobe à gauche
SEGMENTS={
"apical":(1,"apical","Au sommet du poumon","#a89749","upper","upper"),
"posterior":(2,"postérieur","En haut et en arrière","#637ca1","upper","upper"),
"anterior":(3,"antérieur","En haut et en avant","#9a5753","upper","upper"),
"lateral":(4,"latéral","Sur le côté du lobe moyen","#816695","middle",None),
"medial":(5,"médial","En avant du lobe moyen, près du cœur","#a9a599","middle",None),
"lingular_superior":(4,"lingulaire supérieur","Dans le haut de la lingula","#816695",None,"upper"),
"lingular_inferior":(5,"lingulaire inférieur","Dans le bas de la lingula, près du cœur","#a9a599",None,"upper"),
"superior":(6,"supérieur du lobe inférieur","En haut du lobe inférieur, en arrière","#5e8562","lower","lower"),
"basal_medial":(7,"basal médial","À la base, du côté du cœur","#704a3e","lower","lower"),
"basal_anterior":(8,"basal antérieur","À la base, en avant","#4a8481","lower","lower"),
"basal_lateral":(9,"basal latéral","À la base, sur le côté","#a1744b","lower","lower"),
"basal_posterior":(10,"basal postérieur","À la base, en arrière","#3e6348","lower","lower"),
}
EXTRA={
"apical":"À gauche, il est souvent réuni au segment postérieur en un segment apico-postérieur.",
"posterior":"À gauche, il est souvent réuni au segment apical en un segment apico-postérieur.",
"superior":"Chez une personne couchée sur le dos, il est l'un des plus bas : un liquide avalé de travers peut s'y accumuler.",
"basal_medial":"À gauche, il est petit et souvent réuni au segment basal antérieur.",
}
BRONCHI={
"main":("Bronche principale","Entre la trachée et le hile du poumon","Conduit l'air de la trachée vers le poumon.","À droite, elle est plus large, plus courte et plus verticale qu'à gauche. Un petit objet avalé de travers part donc plus souvent à droite.\nSur ce modèle, la pièce comprend tout ce qui se trouve hors des lobes.","#a98c48"),
"upper":("Bronches du lobe supérieur","Dans le lobe supérieur","Distribuent l'air dans le lobe supérieur.","La bronche lobaire se divise en bronches segmentaires, une par segment, puis en branches de plus en plus fines.","#9a5753"),
"middle":("Bronches du lobe moyen","Dans le lobe moyen","Distribuent l'air dans le lobe moyen.","La bronche lobaire moyenne se divise en deux bronches segmentaires, latérale et médiale.","#a99d81"),
"lower":("Bronches du lobe inférieur","Dans le lobe inférieur","Distribuent l'air dans le lobe inférieur.","La bronche lobaire inférieure donne d'abord la bronche du segment supérieur, puis celles des segments de la base.","#577c90"),
}

def enrich_v28(parts,expansions,part):
    idx={p["id"]:p for p in parts}; links=[]
    def add(ident,name,place,role,structure,detail,source,color,aliases,note):
        part(ident,name,"respiratory","Thorax",place,role,structure,[],source,"both")
        p=parts[-1]; idx[ident]=p
        p.update(source_required=True,detail_only=True,study_group="lung",color=color,aliases=aliases,mesh_notes=note); expansions[ident]=(source,detail)
    for side in ("droit","gauche"):
        for key,(name,place,detail,color) in LOBES.items():
            if key=="middle" and side=="gauche": continue
            ident=f"lung_lobe_{key}_{side}"
            add(ident,f"{name} · poumon {side}",f"{place} · poumon {side}","Participe aux échanges d'oxygène et de gaz carbonique entre l'air et le sang.","Partie du poumon limitée par les fissures, avec sa propre bronche lobaire.",detail,LUNG,color,"lobe pulmonaire lobaire fissure scissure poumon","Le lobe est une pièce séparée dans la source.")
            links+=[(f"lung_{side}",ident),(ident,f"bronchi_{key}_{side}")]
        for key,(number,name,place,color,right,left) in SEGMENTS.items():
            lobe=right if side=="droit" else left
            if not lobe: continue
            ident=f"lung_segment_{key}_{side}"
            detail="Chaque segment a sa propre bronche et sa propre artère : un chirurgien peut donc en retirer un seul."
            add(ident,f"Segment {name} (S{number}) · poumon {side}",f"{place} · poumon {side}","Participe aux échanges gazeux, comme une unité à part dans le poumon.","Portion du poumon en forme de pyramide, dont la pointe est tournée vers le hile.",detail+("\n"+EXTRA[key] if key in EXTRA else ""),LUNG,color,f"segment bronchopulmonaire broncho-pulmonaire s{number} poumon","Lobe de BodyParts3D divisé d'après les segments de l'atlas HuBMAP (CC BY 4.0). Les limites internes sont approchées.")
            links+=[(f"lung_lobe_{lobe}_{side}",ident),(ident,f"bronchi_{lobe}_{side}")]
        for key,(name,place,role,detail,color) in BRONCHI.items():
            if key=="middle" and side=="gauche": continue
            ident=f"bronchi_{key}_{side}"; end=("droite" if side=="droit" else side) if key=="main" else f"poumon {side}"
            add(ident,f"{name} · {end}",f"{place} · poumon {side}",role,"Conduits maintenus ouverts par du cartilage, qui disparaît dans les branches les plus fines.",detail,AIRWAY,color,"bronche lobaire segmentaire arbre bronchique","Partie de l'arbre bronchique de BodyParts3D, découpée selon les lobes.")
            links.append(("bronchi",ident)); links.append((ident,"trachea") if key=="main" else (ident,f"bronchi_main_{side}"))
    for a,b in links:
        for i,j in ((a,b),(b,a)):
            idx[i].setdefault("related",[])
            if j not in idx[i]["related"]: idx[i]["related"].append(j)
