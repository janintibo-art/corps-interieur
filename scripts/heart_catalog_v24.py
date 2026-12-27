"""V24 : vraies cavités du cœur, septum interventriculaire et valve aortique."""
HEART="19-1-heart-anatomy"
CUT=" Pièce découpée dans la paroi du cœur de BodyParts3D : la limite avec les pièces voisines est approchée."
# clé : couleur, structure, détail
CHAMBERS={
"atrium_right":("#6880ae","Cavité à paroi mince, dans le prolongement des deux veines caves.","Les veines caves et le sinus coronaire y ramènent le sang pauvre en oxygène. Il passe ensuite dans le ventricule droit par la valve tricuspide.\nSur ce modèle, la pièce comprend la fin des veines caves."),
"atrium_left":("#c67a5b","Cavité à paroi mince, la plus en arrière du cœur.","Les veines pulmonaires y amènent le sang oxygéné. Il passe ensuite dans le ventricule gauche par la valve mitrale.\nUne petite poche, l'auricule gauche, se prolonge vers l'avant."),
"ventricle_right":("#4163a6","Cavité à paroi musculaire assez mince, enroulée devant le ventricule gauche.","Elle envoie le sang vers les poumons par la valve pulmonaire. La pression y est bien plus basse que dans le ventricule gauche, d'où une paroi plus mince."),
"ventricle_left":("#b23c44","Cavité à paroi musculaire épaisse, qui forme la pointe du cœur.","Elle envoie le sang dans tout le corps par la valve aortique. Sa paroi est environ trois fois plus épaisse que celle du ventricule droit."),
}

REBUILT="Valve reconstituée par l'application, à la taille du passage mesuré dans le cœur."
WATCH="\nAvec le bouton Animer, on la voit s'ouvrir et se fermer. Le rythme « Au ralenti » aide à suivre."

def enrich_v24(parts,expansions,part):
    idx={p["id"]:p for p in parts}
    for ident,(color,structure,detail) in CHAMBERS.items():
        idx[ident].update(shapes=[],source_required=True,color=color,structure=structure,mesh_notes=CUT.strip())
        expansions[ident]=(HEART,detail)
    # V36 : les quatre valves sont reconstituées par build_valves.py, au repos fermées.
    for ident in ("valve_mitral","valve_tricuspid","valve_pulmonary","valve_aortic"): idx[ident].update(shapes=[],source_required=True,color="#e2b99a",mesh_notes=REBUILT)
    idx["valve_mitral"]["structure"]="Valve à deux feuillets, un en avant et un en arrière, retenus par des cordages."
    idx["valve_tricuspid"]["structure"]="Valve à trois feuillets : antérieur, postérieur et septal, retenus par des cordages."
    idx["valve_pulmonary"]["structure"]="Valve formée de trois cuspides en forme de poche, sans cordages."
    idx["valve_aortic"]["structure"]="Valve formée de trois cuspides en forme de poche, sans cordages."
    expansions["valve_mitral"]=(HEART,"Quand elle se ferme, ses deux feuillets se touchent le long d'une ligne courbe.\nLe feuillet avant est le plus haut ; le feuillet arrière borde la plus grande partie de l'anneau."+WATCH)
    expansions["valve_tricuspid"]=(HEART,"Elle s'ouvre et se ferme en même temps que la valve mitrale, entre l'atrium et le ventricule droits."+WATCH)
    expansions["valve_pulmonary"]=(HEART,"Elle s'ouvre quand le ventricule droit se contracte, puis se ferme quand il se relâche."+WATCH)
    expansions["valve_aortic"]=(HEART,"Elle s'ouvre quand le ventricule gauche se contracte et se ferme quand il se relâche.\nLes artères coronaires partent juste au-dessus de ses cuspides."+WATCH)
    part("ventricular_septum","Septum interventriculaire","cardio","Thorax","Cloison entre les deux ventricules","Sépare le sang pauvre en oxygène, à droite, du sang oxygéné, à gauche.","Cloison surtout musculaire, avec une petite partie fibreuse près des valves.",[],HEART,"both")
    p=parts[-1]; p.update(source_required=True,detail_only=True,study_group="cardiac",color="#c9a25e",aliases="cloison ventricules septum cardiaque communication interventriculaire",mesh_notes=CUT.strip()); idx[p["id"]]=p
    expansions[p["id"]]=(HEART,"Il bombe normalement vers le ventricule droit et se contracte avec le ventricule gauche.\nUne partie du système électrique du cœur y descend vers la pointe.")
    for a,b in [("ventricular_septum",x) for x in ("ventricle_left","ventricle_right","heart")]:
        for i,j in ((a,b),(b,a)):
            idx[i].setdefault("related",[])
            if j not in idx[i]["related"]: idx[i]["related"].append(j)
