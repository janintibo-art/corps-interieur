"""V25 : intérieur de l'œil, onze pièces par côté (atlas HuBMAP homme et femme)."""
EYE="14-1-sensory-perception"
FEMININE={"sclera","cornea","choroid","retina","macula","optic_disc","zonule"}
SIZE="Le globe de l'application est plus grand que nature : la pièce de l'atlas HuBMAP a été agrandie pour y tenir."
# clé : nom, emplacement, rôle, structure, détail, couleur, transparence, pièces liées, autres noms, note
PIECES={
"sclera":("Sclère","Enveloppe blanche de l'œil, sauf à l'avant","Donne sa forme à l'œil et le protège.","Paroi fibreuse, blanche et opaque.","C'est le « blanc de l'œil ». Les six muscles qui font bouger l'œil s'y attachent.\nÀ l'avant, elle se prolonge par la cornée.","#d6d0c4",1,["cornea","choroid"],"sclérotique blanc de l'œil limbe","L'anneau qui la relie à la cornée, le limbe, est compris dans la pièce."),
"cornea":("Cornée","À l'avant de l'œil, devant l'iris","Laisse entrer la lumière et commence à la faire converger.","Paroi transparente et bombée, sans vaisseaux sanguins.","Elle assure environ les deux tiers de la puissance optique de l'œil. Le cristallin fait le reste et règle la netteté.\nElle est très sensible au toucher.","#a9d3e6",.28,["sclera","iris","lens"],"hublot transparent kératite","Affichée transparente, sauf quand elle est sélectionnée."),
"iris":("Iris","Entre la cornée et le cristallin","Règle la quantité de lumière qui entre dans l'œil.","Disque musculaire coloré, percé en son centre par la pupille.","La pupille est une ouverture, pas une pièce : elle se resserre à la lumière vive et s'élargit dans l'obscurité.\nLa couleur des yeux dépend surtout de la quantité de mélanine de l'iris.","#5f8a86",1,["cornea","lens","ciliary_body"],"pupille couleur des yeux","La couleur affichée est un choix de l'application."),
"lens":("Cristallin","Juste derrière l'iris et la pupille","Règle la netteté selon la distance.","Lentille transparente et souple, sans vaisseaux sanguins.","Il se bombe pour voir de près et s'aplatit pour voir de loin : c'est l'accommodation.\nIl perd de la souplesse avec l'âge, c'est la presbytie. Quand il devient opaque, on parle de cataracte.","#efe3a4",1,["zonule","ciliary_body","iris"],"lentille accommodation presbytie cataracte",""),
"ciliary_body":("Corps ciliaire","En anneau, derrière le bord de l'iris","Règle la forme du cristallin et produit l'humeur aqueuse.","Anneau qui contient le muscle ciliaire et relie l'iris à la choroïde.","Quand le muscle ciliaire se contracte, les fibres du ligament suspenseur se relâchent et le cristallin se bombe.","#8d4a3c",1,["zonule","lens","iris","choroid"],"muscle ciliaire humeur aqueuse accommodation",""),
"zonule":("Ligament suspenseur du cristallin","Entre le corps ciliaire et le cristallin","Maintient le cristallin en place et lui transmet l'action du muscle ciliaire.","Couronne de fines fibres.","Quand ses fibres sont tendues, le cristallin est aplati et l'œil voit net au loin.","#d9d4c8",1,["lens","ciliary_body"],"zonule de zinn fibres zonulaires",""),
"choroid":("Choroïde","Entre la sclère et la rétine","Nourrit la partie externe de la rétine.","Couche mince, riche en vaisseaux sanguins et en pigments.","Ses pigments absorbent la lumière en excès, ce qui limite les reflets dans l'œil.","#7c2f2e",1,["sclera","retina","ciliary_body"],"uvée vaisseaux",""),
"retina":("Rétine","Couche interne, au fond de l'œil","Transforme la lumière en signaux nerveux.","Tissu nerveux mince, qui contient les cônes et les bâtonnets.","Les cônes servent à la vision des couleurs et des détails, les bâtonnets à la vision en faible lumière.\nSes signaux partent vers le cerveau par le nerf optique.","#e39467",1,["macula","optic_disc","choroid","vitreous"],"cônes bâtonnets photorécepteurs",""),
"macula":("Macula","Au fond de l'œil, dans l'axe du regard","Assure la vision précise du centre du regard.","Petite zone de la rétine, très riche en cônes en son centre, la fovéa.","C'est elle qui permet de lire et de reconnaître les visages.\nElle est du côté de la tempe par rapport à la papille optique.","#d7ad2c",1,["retina","optic_disc"],"tache jaune macula lutea fovéa dmla",""),
"optic_disc":("Papille optique","Au fond de l'œil, du côté du nez","Laisse sortir les fibres de la rétine, qui forment le nerf optique.","Petit disque pâle, sans cellules sensibles à la lumière.","Cette zone ne voit rien : c'est la tache aveugle. On ne s'en aperçoit pas, car l'autre œil et le cerveau complètent l'image.","#f6e6bd",1,["retina","macula","optic_nerve"],"disque optique tache aveugle nerf optique","La papille vient de l'atlas HuBMAP et le nerf optique de BodyParts3D : ils ne se rejoignent pas exactement."),
"vitreous":("Corps vitré","Grande cavité derrière le cristallin","Remplit l'œil et laisse passer la lumière jusqu'à la rétine.","Gel transparent, composé presque entièrement d'eau.","Avec l'âge, il se liquéfie en partie. De petits amas peuvent alors passer dans le champ de vision : ce sont les corps flottants.","#b9dce4",.22,["retina","lens"],"humeur vitrée gel corps flottants","Affiché transparent, sauf quand il est sélectionné."),
}

def enrich_v25(parts,expansions,part):
    idx={p["id"]:p for p in parts}
    def link(a,b):
        for i,j in ((a,b),(b,a)):
            idx[i].setdefault("related",[])
            if j not in idx[i]["related"]: idx[i]["related"].append(j)
    links=[]
    for key,(name,place,role,structure,detail,color,opacity,related,aliases,note) in PIECES.items():
        for side in ("droit","gauche"):
            ident=f"eye_{key}_{side}"
            part(ident,f"{name} · œil {side}","nervous","Tête",f"{place} · œil {side}",role,structure,[],EYE,"both")
            p=parts[-1]; idx[ident]=p
            p.update(source_required=True,detail_only=True,study_group="eye",color=color,aliases=aliases+" œil oeil yeux",mesh_notes=(note+" "+SIZE).strip())
            if opacity<1: p["opacity"]=opacity
            expansions[ident]=(EYE,detail)
            links+=[(ident,f"optic_nerve_{side}" if r=="optic_nerve" else f"eye_{r}_{side}") for r in related]
            if key in ("sclera","cornea","iris","lens","retina"): links.append(("eyeballs",ident))
    for a,b in links: link(a,b)
    idx["eyeballs"]["mesh_notes"]="Les deux yeux forment une seule pièce dans la source. Pour voir l'intérieur, choisissez la région « Œil droit » ou « Œil gauche »."
