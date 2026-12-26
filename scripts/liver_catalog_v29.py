"""V29 : segments du foie, voies biliaires, conduits du pancréas et veines du foie."""
LIVER="23-6-accessory-organs-in-digestion-the-liver-pancreas-and-gallbladder"
SEGMENTS=[ # emplacement, couleur
("À l'arrière, contre la veine cave inférieure","#a5554f","C'est le lobe caudé. Il reçoit du sang des deux branches de la veine porte et se vide directement dans la veine cave."),
("À gauche, en haut","#5f7fae","Avec le segment 3, il forme la partie du foie à gauche du ligament falciforme."),
("À gauche, en bas","#5f9468","Avec le segment 2, il forme la partie du foie à gauche du ligament falciforme."),
("Au milieu, à droite du ligament falciforme","#b39a45","Il appartient au foie gauche, même s'il est au centre. On le divise souvent en 4a, en haut, et 4b, en bas."),
("À droite, en bas et en avant","#8564a0","La vésicule biliaire est logée entre lui et le segment 4."),
("À droite, en bas et en arrière","#4c918f","Il est proche du rein droit."),
("À droite, en haut et en arrière","#b27f4d","Il est caché derrière les côtes, sous le diaphragme."),
("À droite, en haut et en avant","#a8a294","Il forme le haut du dôme du foie, sous le diaphragme."),
]
PLACED="Pièce de l'atlas HuBMAP placée d'après le foie, la vésicule biliaire et le pancréas de l'application."
# clé : nom, système, emplacement, rôle, structure, détail, couleur, pièces liées, autres noms
TUBES={
"bile_duct_hepatic_right":("Conduit hépatique droit","digestive","À la sortie du foie, à droite","Évacue la bile de la partie droite du foie.","Fin conduit de la voie biliaire.","Il rejoint le conduit hépatique gauche pour former le conduit hépatique commun.","#8f9b3c",["bile_duct_hepatic_common","liver"],"canal hépatique voie biliaire bile"),
"bile_duct_hepatic_left":("Conduit hépatique gauche","digestive","À la sortie du foie, vers la gauche","Évacue la bile de la partie gauche du foie.","Fin conduit de la voie biliaire.","Il est en général plus long que le conduit hépatique droit.","#a9a848",["bile_duct_hepatic_common","liver"],"canal hépatique voie biliaire bile"),
"bile_duct_hepatic_common":("Conduit hépatique commun","digestive","Sous le foie, devant la veine porte","Conduit la bile vers le conduit cholédoque ou vers la vésicule biliaire.","Conduit formé par la réunion des conduits hépatiques droit et gauche.","Il se termine là où le conduit cystique le rejoint. Au-delà, il s'appelle conduit cholédoque.","#7f8f35",["bile_duct_hepatic_right","bile_duct_hepatic_left","bile_duct_cystic","bile_duct_common"],"canal hépatique commun voie biliaire principale bile"),
"bile_duct_cystic":("Conduit cystique","digestive","Entre la vésicule biliaire et la voie biliaire principale","Remplit et vide la vésicule biliaire.","Petit conduit sinueux, avec des replis à l'intérieur.","La bile y passe dans les deux sens : vers la vésicule entre les repas, vers l'intestin pendant la digestion.\nUn calcul qui le bloque provoque une douleur appelée colique hépatique.","#5f8a4a",["gallbladder","bile_duct_hepatic_common","bile_duct_common"],"canal cystique calcul biliaire bile"),
"bile_duct_common":("Conduit cholédoque","digestive","Du dessous du foie au duodénum, à travers la tête du pancréas","Amène la bile dans l'intestin.","Conduit formé par la réunion du conduit hépatique commun et du conduit cystique.","Il rejoint le conduit pancréatique juste avant le duodénum, dans l'ampoule hépato-pancréatique, comprise dans cette pièce.\nS'il est bouché, la bile s'accumule et la peau peut devenir jaune : c'est une cause d'ictère.","#6d7a2c",["bile_duct_hepatic_common","bile_duct_cystic","pancreatic_duct_main","pancreas","small_intestine"],"canal cholédoque ampoule de vater jaunisse ictère bile"),
"pancreatic_duct_main":("Conduit pancréatique","digestive","Dans toute la longueur du pancréas","Amène le suc pancréatique dans le duodénum.","Conduit principal du pancréas, de la queue à la tête.","Le suc pancréatique contient des enzymes qui digèrent les graisses, les protéines et les sucres complexes.","#3f86a3",["pancreas","bile_duct_common","pancreatic_duct_accessory"],"canal de wirsung suc pancréatique"),
"pancreatic_duct_accessory":("Conduit pancréatique accessoire","digestive","Dans la tête du pancréas","Évacue une partie du suc pancréatique de la tête du pancréas.","Petit conduit, variable selon les personnes.","Quand il s'ouvre dans le duodénum, c'est un peu au-dessus du conduit principal.","#6fa9b8",["pancreas","pancreatic_duct_main"],"canal de santorini"),
"portal_vein":("Veine porte","cardio","Derrière le pancréas, jusqu'au hile du foie","Amène au foie le sang venu de l'intestin, de l'estomac, de la rate et du pancréas.","Grosse veine courte, qui se divise en une branche droite et une branche gauche.","Elle apporte environ les trois quarts du sang du foie. Le reste vient de l'artère hépatique.\nLe foie traite ainsi les nutriments avant qu'ils ne gagnent le reste du corps.","#4a6fb5",["liver","small_intestine","pancreas"],"système porte tronc porte"),
"hepatic_vein_right":("Veine hépatique droite","cardio","Dans la partie droite du foie","Ramène le sang du foie vers la veine cave inférieure.","Longue veine, sans valvules.","Elle passe entre les segments 5 et 8, en avant, et les segments 6 et 7, en arrière.","#5b87c9",["liver","vena_cava"],"veine sus-hépatique"),
"hepatic_vein_middle":("Veine hépatique moyenne","cardio","Au milieu du foie","Ramène le sang du foie vers la veine cave inférieure.","Veine située entre le foie droit et le foie gauche.","Elle passe entre le segment 4, à gauche, et les segments 5 et 8, à droite. Elle rejoint souvent la veine hépatique gauche avant la veine cave.","#3f63a0",["liver","vena_cava"],"veine sus-hépatique"),
"hepatic_vein_left":("Veine hépatique gauche","cardio","Dans la partie gauche du foie","Ramène le sang du foie vers la veine cave inférieure.","Veine de la partie gauche du foie.","Elle reçoit surtout le sang des segments 2 et 3.","#7da2d8",["liver","vena_cava"],"veine sus-hépatique"),
}

def enrich_v29(parts,expansions,part):
    idx={p["id"]:p for p in parts}; links=[]
    def add(ident,name,system,place,role,structure,detail,color,aliases,note):
        part(ident,name,system,"Abdomen",place,role,structure,[],LIVER,"both")
        p=parts[-1]; idx[ident]=p
        p.update(source_required=True,detail_only=True,study_group="liver",color=color,aliases=aliases,mesh_notes=note); expansions[ident]=(LIVER,detail)
    for n,(place,color,detail) in enumerate(SEGMENTS,1):
        add(f"liver_segment_{n}",f"Segment {n} du foie"+(" · lobe caudé" if n==1 else ""),"digestive",place,"Assure, comme les autres segments, la production de bile et le traitement des nutriments.","Portion du foie avec sa propre branche de la veine porte, de l'artère hépatique et de la voie biliaire.",detail+"\nUn chirurgien peut retirer un segment et laisser les autres en place.",color,"segment de couinaud hépatique foie "+["i","ii","iii","iv","v","vi","vii","viii"][n-1],"Foie de BodyParts3D divisé d'après les segments de l'atlas HuBMAP (CC BY 4.0). Les limites internes sont approchées.")
        links.append(("liver",f"liver_segment_{n}"))
    for ident,(name,system,place,role,structure,detail,color,related,aliases) in TUBES.items():
        add(ident,name,system,place,role,structure,detail,color,aliases+" foie",PLACED); links+=[(ident,r) for r in related]
    links+=[("gallbladder","liver_segment_4"),("gallbladder","liver_segment_5"),("vena_cava","liver_segment_1")]
    for a,b in links:
        for i,j in ((a,b),(b,a)):
            idx[i].setdefault("related",[])
            if j not in idx[i]["related"]: idx[i]["related"].append(j)
