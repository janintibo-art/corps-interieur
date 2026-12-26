"""V32 : lobes du thymus, amygdales palatines et ganglion lymphatique ouvert."""
LYMPH="21-1-anatomy-of-the-lymphatic-and-immune-systems"
THYMUS="Lobe du thymus de BodyParts3D, déjà séparé dans la source. Le thymus change beaucoup avec l'âge."
TONSIL="Pièce de l'atlas HuBMAP, réduite et placée entre l'os hyoïde et le palais de l'application. La paroi de la gorge n'est pas représentée."
NODE="Pièce de l'atlas HuBMAP en grandeur réelle. Sa place dans l'abdomen est un choix de l'application."
SIDES={
"thymus_lobe":("Lobe {} du thymus","thymus","Thorax","Derrière le sternum, devant le cœur et les gros vaisseaux","Participe à la maturation des lymphocytes T.","Lobe formé de nombreux petits lobules, avec un cortex et une médulla.","Les deux lobes sont accolés, mais distincts. Ils ont rarement la même taille.\nLe thymus est très actif pendant l'enfance. Il est ensuite peu à peu remplacé par de la graisse.",("#b0704a","#8a6699"),["thymus","heart","sternum"],"thymique lymphocyte t immunité",THYMUS),
"tonsil_palatine":("Amygdale palatine {}","tonsil","Tête et cou","Sur le côté de la gorge, derrière la langue et sous le palais","Repère les microbes qui entrent par la bouche et le nez.","Masse de tissu lymphoïde, creusée de petites cavités appelées cryptes.","C'est elle qu'on voit au fond de la gorge, bouche ouverte. Elle gonfle pendant une angine.\nIl existe d'autres amygdales, au fond du nez et à la base de la langue ; elles ne sont pas représentées.",("#a5554f","#a5554f"),["hyoid","palatine_{}","muscle_medial_pterygoid_{}"],"tonsille angine gorge pharynx immunité",TONSIL),
}
# clé : nom, emplacement, rôle, structure, détail, couleur, transparence, autres noms
PIECES={
"capsule":("Ganglion lymphatique · capsule","Enveloppe du ganglion","Entoure et protège le ganglion.","Enveloppe fibreuse, en forme de haricot.","Des cloisons partent de la capsule vers l'intérieur.\nLe corps contient plusieurs centaines de ganglions, surtout au cou, sous les bras, à l'aine et dans l'abdomen. Un seul est représenté.","#b58f6a",.3,"nœud lymphatique"),
"medulla":("Ganglion lymphatique · médulla","Au centre du ganglion","Filtre la lymphe avant sa sortie.","Cordons de cellules immunitaires, séparés par de petits canaux.","Elle contient des macrophages et des plasmocytes, qui produisent des anticorps.\nLe cortex, où se trouvent surtout les lymphocytes, occupe l'espace entre la médulla et la capsule. Il n'est pas représenté.","#8564a0",1,"moelle du ganglion plasmocyte"),
"afferent":("Vaisseaux lymphatiques afférents","Sur la face bombée du ganglion","Amènent la lymphe au ganglion.","Petits vaisseaux munis de valvules.","Il y en a plusieurs pour un ganglion. La lymphe y arrive des tissus voisins, avec d'éventuels microbes.","#4c918f",1,"vaisseau afférent lymphe"),
"efferent":("Vaisseau lymphatique efférent","Dans le creux du ganglion, le hile","Emporte la lymphe filtrée.","Vaisseau plus large et moins nombreux que les vaisseaux afférents.","La lymphe repart vers d'autres ganglions, puis rejoint le sang près des clavicules.","#a99a3e",1,"vaisseau efférent hile lymphe"),
}

def enrich_v32(parts,expansions,part):
    idx={p["id"]:p for p in parts}; links=[("spleen","lymph_node_capsule"),("thymus_lobe_droit","thymus_lobe_gauche"),("tonsil_palatine_droit","tonsil_palatine_gauche")]
    def add(ident,group,region,name,place,role,structure,detail,color,aliases,note):
        part(ident,name,"lymphatic",region,place,role,structure,[],LYMPH,"both")
        p=parts[-1]; idx[ident]=p; expansions[ident]=(LYMPH,detail)
        p.update(source_required=True,detail_only=True,study_group=group,color=color,aliases=aliases,mesh_notes=note)
        return p
    for key,(name,group,region,place,role,structure,detail,colors,related,aliases,note) in SIDES.items():
        for side,color in zip(("droit","gauche"),colors):
            word="droite" if key=="tonsil_palatine" and side=="droit" else side
            add(f"{key}_{side}",group,region,name.format(word),f"{place} · côté {side}",role,structure,detail,color,aliases,note)
            links+=[(f"{key}_{side}",r.format(side)) for r in related]
    for key,(name,place,role,structure,detail,color,opacity,aliases) in PIECES.items():
        p=add("lymph_node_"+key,"lymph_node","Abdomen",name,place,role,structure,detail,color,aliases+" ganglion lymphatique lymphe immunité",NODE)
        if opacity<1: p["opacity"]=opacity
        links+=[("lymph_node_"+key,"lymph_node_"+other) for other in PIECES if other!=key]
    for a,b in links:
        for i,j in ((a,b),(b,a)):
            idx[i].setdefault("related",[])
            if j not in idx[i]["related"]: idx[i]["related"].append(j)
