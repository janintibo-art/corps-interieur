"""V27 : cartilages et muscles du larynx (atlas HuBMAP)."""
LARYNX="22-1-organs-and-structures-of-the-respiratory-system"
NERVE="Il est commandé par le nerf laryngé récurrent, une branche du nerf vague."
FIT="Pièce de l'atlas HuBMAP placée d'après le cartilage thyroïde et le haut de la trachée de l'application."
MUSCLE=FIT+" Chez la femme, c'est le muscle de l'atlas masculin, ajusté au larynx féminin."
THYROID="laryngeal_cartilage"
# clé : nom, paire, emplacement, rôle, structure, détail, couleur, pièces liées (@ = même côté), autres noms, note
CARTILAGES={
"cricoid":("Cartilage cricoïde",False,"Sous le cartilage thyroïde, au-dessus de la trachée","Soutient le larynx et garde le passage de l'air ouvert.","Anneau complet, plus haut en arrière qu'en avant.","C'est le seul anneau cartilagineux complet des voies respiratoires.\nLes cartilages aryténoïdes sont posés sur son bord arrière.","#8fb3c9",[THYROID,"trachea","@arytenoid","@cricothyroid"],"anneau cricoïde",FIT+" La trachée de BodyParts3D comprend aussi un cricoïde, moins détaillé : elle est masquée quand cette pièce est sélectionnée."),
"epiglottis":("Épiglotte",False,"Derrière la base de la langue et l'os hyoïde","Aide à fermer l'entrée du larynx pendant la déglutition.","Lame souple de cartilage élastique, en forme de feuille.","Quand on avale, le larynx monte et l'épiglotte bascule vers l'arrière. Les aliments passent alors vers l'œsophage.\nSa pointe est attachée à l'intérieur du cartilage thyroïde.","#d9b76a",[THYROID,"hyoid","thyroepiglottic"],"cartilage épiglottique déglutition fausse route",FIT),
"arytenoid":("Cartilage aryténoïde",True,"Sur le bord arrière du cricoïde","Écarte, rapproche et tend le pli vocal.","Petite pyramide mobile de cartilage.","Le pli vocal s'attache à sa pointe avant. Presque tous les muscles qui règlent l'ouverture des plis vocaux s'y fixent.","#7fa77a",["cricoid","@corniculate","@posterior_cricoarytenoid","@lateral_cricoarytenoid","@thyroarytenoid","interarytenoid"],"aryténoïde corde vocale pli vocal",FIT),
"corniculate":("Cartilage corniculé",True,"Au sommet du cartilage aryténoïde","Prolonge le cartilage aryténoïde vers l'arrière.","Très petit nodule de cartilage élastique.","Il soutient le repli de muqueuse qui relie l'aryténoïde à l'épiglotte.","#b7a1cf",["@arytenoid"],"cartilage de santorini",FIT),
}
MUSCLES={
"cricothyroid":("Muscle crico-thyroïdien",True,"À l'avant, entre le cricoïde et le cartilage thyroïde","Tend les plis vocaux, ce qui rend la voix plus aiguë.","Petit muscle strié en éventail.","Il fait basculer le cricoïde et le cartilage thyroïde l'un par rapport à l'autre.\nC'est le seul muscle interne du larynx commandé par le nerf laryngé supérieur.","#b5524e",["cricoid",THYROID],"cricothyroïdien voix aiguë",MUSCLE),
"posterior_cricoarytenoid":("Muscle crico-aryténoïdien postérieur",True,"À l'arrière du cricoïde","Écarte les plis vocaux pour laisser passer l'air.","Muscle strié en éventail.","C'est le seul muscle qui ouvre l'espace entre les plis vocaux. "+NERVE,"#8f3b44",["cricoid","@arytenoid","@lateral_cricoarytenoid"],"cricoaryténoïdien respiration abducteur",MUSCLE),
"lateral_cricoarytenoid":("Muscle crico-aryténoïdien latéral",True,"Sur le côté du cricoïde","Rapproche les plis vocaux.","Petit muscle strié.","Il fait pivoter le cartilage aryténoïde vers l'intérieur. "+NERVE,"#c9756a",["cricoid","@arytenoid","@posterior_cricoarytenoid"],"cricoaryténoïdien adducteur",MUSCLE),
"thyroarytenoid":("Muscle thyro-aryténoïdien",True,"Entre le cartilage thyroïde et l'aryténoïde","Raccourcit et détend le pli vocal, ce qui rend la voix plus grave.","Muscle strié mince, dans l'épaisseur du pli vocal et au-dessus.","Sa partie interne forme le muscle vocal. "+NERVE,"#a8443f",[THYROID,"@arytenoid","vocalis"],"thyroaryténoïdien voix grave corde vocale",MUSCLE),
"vocalis":("Muscle vocal",False,"Dans l'épaisseur des plis vocaux","Règle finement la tension des plis vocaux.","Faisceau interne du muscle thyro-aryténoïdien, de chaque côté.","Les plis vocaux, ou cordes vocales, vibrent au passage de l'air et produisent le son de la voix.\nLa source représente les deux côtés en une seule pièce.","#e08a6d",["thyroarytenoid_droit","thyroarytenoid_gauche","arytenoid_droit","arytenoid_gauche",THYROID],"vocalis corde vocale pli vocal voix parole",MUSCLE),
"interarytenoid":("Muscle inter-aryténoïdien",False,"À l'arrière, entre les deux aryténoïdes","Rapproche les deux cartilages aryténoïdes.","Muscle strié, avec des fibres transversales et obliques.","Il ferme la partie arrière de l'espace entre les plis vocaux. "+NERVE,"#9c5a4a",["arytenoid_droit","arytenoid_gauche"],"aryténoïdien transverse oblique",MUSCLE),
"thyroepiglottic":("Muscle thyro-épiglottique",False,"Entre le cartilage thyroïde et l'épiglotte","Agit sur l'ouverture de l'entrée du larynx.","Fines fibres qui prolongent le muscle thyro-aryténoïdien.","Son développement varie selon les personnes.\nLa source représente les deux côtés en une seule pièce.","#cf9a86",["epiglottis",THYROID],"thyroépiglottique",MUSCLE),
}

def enrich_v27(parts,expansions,part):
    idx={p["id"]:p for p in parts}; links=[]
    for table,system in ((CARTILAGES,"respiratory"),(MUSCLES,"muscles")):
        for key,(name,paired,place,role,structure,detail,color,related,aliases,note) in table.items():
            for side in (("_droit","_gauche") if paired else ("",)):
                ident=f"larynx_{key}{side}"; word=side[1:]
                part(ident,name+(f" · {word}" if side else ""),system,"Cou",place+(f" · côté {word}" if side else ""),role,structure,[],LARYNX,"both")
                p=parts[-1]; idx[ident]=p
                p.update(source_required=True,detail_only=True,study_group="larynx",color=color,aliases=aliases+" larynx",mesh_notes=note)
                expansions[ident]=(LARYNX,detail)
                for r in related:
                    if r in (THYROID,"trachea","hyoid"): links.append((ident,r))
                    elif r[0]=="@": links+=[(ident,f"larynx_{r[1:]}{s}") for s in ((side,) if side else ("_droit","_gauche"))]
                    else: links.append((ident,"larynx_"+r))
    for a,b in links:
        for i,j in ((a,b),(b,a)):
            idx[i].setdefault("related",[])
            if j not in idx[i]["related"]: idx[i]["related"].append(j)
