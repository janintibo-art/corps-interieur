"""Original introductory French fiches V16: brain surface, deep structures and visual pathway.
The complete brain is an assembly of the same source meshes. No clinical advice."""
import json
from pathlib import Path
CNS="13-2-the-central-nervous-system"
NERVES="13-4-the-peripheral-nervous-system"
SENSES="14-1-sensory-perception"
PINEAL="17-6-the-pineal-gland"
CORTEX="Repli du cortex cérébral : substance grise en surface, substance blanche en profondeur."
NUCLEUS="Noyau de substance grise."
TRACT="Faisceau de fibres nerveuses, donc de substance blanche."
# Teintes de repérage par lobe ; deux nuances séparent les gyrus voisins.
# clé: (nom, localisation, fonction, structure, détail, liens, couleur, synonymes) ; « @ » : même côté.
CORTICAL={
"gyrus_frontal_superior":("Gyrus frontal supérieur","Lobe frontal, bord supérieur de l'hémisphère","Participe à l'attention, à la planification et, dans sa partie postérieure, à la préparation des mouvements.",CORTEX,"Il se prolonge sur la face interne de l'hémisphère, où se trouve notamment l'aire motrice supplémentaire.",["@gyrus_frontal_middle","@gyrus_precentral","@gyrus_cingulate"],"#d98f6b","lobe frontal"),
"gyrus_frontal_middle":("Gyrus frontal moyen","Lobe frontal, entre les gyrus frontaux supérieur et inférieur","Participe à la mémoire de travail, à l'attention et à la prise de décision.",CORTEX,"Il occupe une grande partie de la face externe du cortex préfrontal.",["@gyrus_frontal_superior","@gyrus_frontal_inferior","@gyrus_precentral"],"#e8ab86","lobe frontal préfrontal"),
"gyrus_frontal_inferior":("Gyrus frontal inférieur","Lobe frontal, au-dessus du sillon latéral","Participe au langage et au contrôle des réponses.",CORTEX,"La région de Broca, associée à la production du langage, se trouve dans ce gyrus, le plus souvent dans l'hémisphère gauche.",["@gyrus_frontal_middle","@gyrus_precentral","@insula"],"#cc7d5c","lobe frontal Broca langage"),
"gyrus_precentral":("Gyrus précentral","Lobe frontal, juste devant le sillon central","Commande une grande partie des mouvements volontaires du côté opposé du corps.",CORTEX,"Il contient le cortex moteur primaire. Les parties du corps y sont représentées de façon ordonnée ; la main et le visage y occupent une grande place.",["@gyrus_postcentral","@gyrus_frontal_superior"],"#b9654c","lobe frontal cortex moteur"),
"gyrus_postcentral":("Gyrus postcentral","Lobe pariétal, juste derrière le sillon central","Reçoit les informations du toucher et de la position du corps, venues surtout du côté opposé.",CORTEX,"Il contient le cortex somatosensoriel primaire, organisé selon les parties du corps.",["@gyrus_precentral","@gyrus_supramarginal","@thalamus"],"#cf7f9c","lobe pariétal cortex sensitif"),
"gyrus_supramarginal":("Gyrus supramarginal","Lobe pariétal inférieur, autour de l'extrémité du sillon latéral","Participe au traitement des sons du langage et à l'intégration des sensations.",CORTEX,"Avec le gyrus angulaire, il forme le lobule pariétal inférieur.",["@gyrus_postcentral","@gyrus_angular","@gyrus_temporal_superior"],"#e6aec1","lobe pariétal"),
"gyrus_angular":("Gyrus angulaire","Lobe pariétal inférieur, en arrière du gyrus supramarginal","Participe à la lecture, au calcul et à la compréhension du sens.",CORTEX,"Il se situe au carrefour des lobes pariétal, temporal et occipital.",["@gyrus_supramarginal","@occipital_lobe","@gyrus_temporal_middle"],"#b86484","lobe pariétal"),
"gyrus_temporal_superior":("Gyrus temporal supérieur","Lobe temporal, sous le sillon latéral","Traite les sons et participe à la compréhension du langage.",CORTEX,"Le cortex auditif primaire se trouve sur sa face supérieure, cachée dans le sillon latéral. La région de Wernicke se situe vers sa partie postérieure, le plus souvent à gauche.",["@gyrus_temporal_middle","@gyrus_supramarginal","@medial_geniculate"],"#8fb98a","lobe temporal audition Wernicke"),
"gyrus_temporal_middle":("Gyrus temporal moyen","Lobe temporal, face externe","Participe à la compréhension du sens des mots et, vers l'arrière, à la perception du mouvement.",CORTEX,"Il s'étend entre les gyrus temporaux supérieur et inférieur.",["@gyrus_temporal_superior","@gyrus_temporal_inferior","@gyrus_angular"],"#aed0a6","lobe temporal"),
"gyrus_temporal_inferior":("Gyrus temporal inférieur","Lobe temporal, bord inférieur","Participe à la reconnaissance visuelle des objets.",CORTEX,"Il reçoit des informations visuelles déjà traitées par le lobe occipital.",["@gyrus_temporal_middle","@gyrus_fusiform","@occipital_lobe"],"#74a271","lobe temporal"),
"gyrus_fusiform":("Gyrus fusiforme","Face inférieure des lobes temporal et occipital","Participe à la reconnaissance des visages et des mots écrits.",CORTEX,"Il est situé entre le gyrus temporal inférieur et le gyrus parahippocampique.",["@gyrus_temporal_inferior","@gyrus_parahippocampal","@occipital_lobe"],"#c3dcb0","lobe temporal visages"),
"gyrus_parahippocampal":("Gyrus parahippocampique","Face interne et inférieure du lobe temporal","Participe à la mémoire et à la reconnaissance des lieux.",CORTEX,"Il entoure l'hippocampe et échange avec lui de nombreuses informations.",["@hippocampus","@gyrus_fusiform","@gyrus_cingulate"],"#b79bc9","lobe limbique mémoire"),
"gyrus_cingulate":("Gyrus cingulaire","Face interne de l'hémisphère, au-dessus du corps calleux","Participe aux émotions, à l'attention, à la douleur et au contrôle de l'action.",CORTEX,"Il suit la courbe du corps calleux et appartient au lobe limbique.",["corpus_callosum","@gyrus_frontal_superior","@gyrus_parahippocampal"],"#9c7fb5","lobe limbique cingulum émotion"),
}
DEEP={
"insula":("Insula","Au fond du sillon latéral, cachée par les lobes voisins","Participe à la perception de l'état interne du corps, au goût et à la douleur.",CORTEX,"Il faut écarter les lobes frontal, pariétal et temporal pour la voir.",["@gyrus_frontal_inferior","@gyrus_temporal_superior","@putamen"],"#b59a80","lobe insulaire goût"),
"caudate":("Noyau caudé","Profondeur de l'hémisphère, le long du ventricule latéral","Participe au contrôle des mouvements, à l'apprentissage et à la motivation.",NUCLEUS,"En forme de C, il comprend une tête, un corps et une queue. Avec le putamen, il forme le striatum.",["@putamen","@internal_capsule","@brain_ventricle"],"#d6a24e","noyaux gris centraux ganglions de la base striatum"),
"putamen":("Putamen","Profondeur de l'hémisphère, en dehors du globus pallidus","Participe à la régulation des mouvements et à l'apprentissage des gestes.",NUCLEUS,"Il reçoit des informations de vastes régions du cortex. Avec le globus pallidus, il forme le noyau lenticulaire.",["@caudate","@globus_pallidus","@insula"],"#c4853a","noyaux gris centraux ganglions de la base striatum"),
"globus_pallidus":("Globus pallidus","Profondeur de l'hémisphère, en dedans du putamen","Transmet et module les signaux des noyaux gris qui règlent le mouvement.",NUCLEUS,"Il comporte une partie externe et une partie interne ; la partie interne envoie ses fibres surtout vers le thalamus.",["@putamen","@thalamus","@internal_capsule"],"#ead08a","noyaux gris centraux ganglions de la base pallidum"),
"internal_capsule":("Capsule interne, bras antérieur","Entre le noyau caudé et le noyau lenticulaire","Fait passer des fibres entre le cortex frontal, le thalamus et le tronc cérébral.",TRACT,"La capsule interne entière comprend aussi un genou et un bras postérieur, où passe une grande partie des fibres motrices.",["@caudate","@globus_pallidus","@thalamus"],"#d5c8ae","substance blanche"),
"fornix":("Fornix","Sous le corps calleux, en arche au-dessus du thalamus","Relie l'hippocampe à l'hypothalamus et à d'autres régions profondes.",TRACT,"Il appartient aux circuits de la mémoire et rejoint notamment les corps mamillaires.",["@hippocampus","mammillary_bodies","septum_pellucidum"],"#f0dcc0","trigone cérébral mémoire"),
"choroid_plexus":("Plexus choroïde du ventricule latéral","À l'intérieur du ventricule latéral","Produit du liquide cérébrospinal.","Tissu très vascularisé recouvert d'un épithélium spécialisé.","D'autres plexus choroïdes existent dans les troisième et quatrième ventricules.",["@brain_ventricle"],"#c75f6d","liquide cérébrospinal"),
"optic_nerve":("Nerf optique","De l'arrière de l'œil au chiasma optique","Transmet au cerveau les informations de la rétine.",TRACT,"Il s'agit du deuxième nerf crânien. Ses fibres proviennent des cellules ganglionnaires de la rétine.",["eyeballs","optic_chiasm"],"#e6c65a","nerf crânien II vision"),
"optic_tract":("Tractus optique","Du chiasma optique au thalamus","Transmet les informations de la moitié opposée du champ visuel.",TRACT,"Après le chiasma, chaque tractus réunit des fibres venues des deux yeux.",["optic_chiasm","@lateral_geniculate"],"#d3ae3c","bandelette optique vision"),
"lateral_geniculate":("Corps géniculé latéral","Arrière du thalamus","Relaie les informations visuelles vers le lobe occipital.",NUCLEUS,"Il reçoit la plupart des fibres du tractus optique.",["@optic_tract","@occipital_lobe","@thalamus"],"#b98ac2","thalamus vision relais"),
"medial_geniculate":("Corps géniculé médial","Arrière du thalamus, en dedans du corps géniculé latéral","Relaie les informations auditives vers le lobe temporal.",NUCLEUS,"Il reçoit des fibres venues surtout du colliculus inférieur.",["@inferior_colliculus","@thalamus"],"#9a6fa8","thalamus audition relais"),
"superior_colliculus":("Colliculus supérieur","Face arrière du mésencéphale, en haut","Participe à l'orientation du regard et de la tête vers un stimulus.","Relief du toit du mésencéphale, formé de couches de neurones.","Les quatre colliculus forment ensemble la lame quadrijumelle.",["midbrain","@inferior_colliculus"],"#7fc0b2","tubercule quadrijumeau antérieur regard"),
"inferior_colliculus":("Colliculus inférieur","Face arrière du mésencéphale, sous le colliculus supérieur","Relaie et traite les informations auditives.","Relief du toit du mésencéphale, formé de neurones.","Il participe à la localisation des sons et envoie des fibres au corps géniculé médial.",["midbrain","@superior_colliculus"],"#5b9f91","tubercule quadrijumeau postérieur audition"),
}
# Structures médianes ou fournies en une seule pièce : (…, source, système, surface)
SINGLE={
"cerebellum":("Cervelet","Arrière et bas du crâne, sous les lobes occipitaux","Coordonne les mouvements, l'équilibre et l'apprentissage des gestes.","Deux hémisphères réunis par le vermis, à la surface finement plissée.","Il compare les commandes motrices et les informations sensorielles pour ajuster le mouvement. Il ne déclenche pas lui-même les mouvements volontaires.",["pons","medulla","brain_ventricle_fourth"],"#d8b7a0","équilibre coordination",CNS,"surface"),
"cerebral_white_matter":("Substance blanche des hémisphères","Sous le cortex cérébral","Relie entre elles les régions du cerveau.","Axones, dont beaucoup sont entourés de myéline.","Ses fibres relient des régions d'un même hémisphère, les deux hémisphères entre eux, ou le cortex aux structures plus basses.",["corpus_callosum"],"#d6cec0","myéline axones",CNS,"surface"),
"corpus_callosum":("Corps calleux","Entre les deux hémisphères, au-dessus des ventricules latéraux","Échange les informations entre les hémisphères droit et gauche.",TRACT,"On y distingue d'avant en arrière le rostrum, le genou, le tronc et le splénium.",["septum_pellucidum","brain_ventricle_right","brain_ventricle_left"],"#d9d0c0","hémisphères commissure",CNS,"deep"),
"septum_pellucidum":("Septum pellucidum","Plan médian, entre les deux ventricules latéraux","Sépare les parties antérieures des ventricules latéraux.","Mince cloison tendue entre le corps calleux et le fornix.","Il est formé de deux lames accolées.",["brain_ventricle_right","brain_ventricle_left"],"#d9d0c4","cloison transparente",CNS,"deep"),
"anterior_commissure":("Commissure antérieure","Plan médian, devant les colonnes du fornix","Relie surtout des régions des deux lobes temporaux.",TRACT,"Elle est beaucoup plus petite que le corps calleux.",["corpus_callosum","fornix_droit","fornix_gauche"],"#e3cda6","commissure",CNS,"deep"),
"posterior_commissure":("Commissure postérieure","Plan médian, au-dessus de l'aqueduc cérébral","Participe au réflexe des deux pupilles à la lumière.",TRACT,"Elle croise la ligne médiane à la jonction entre le mésencéphale et le diencéphale.",["cerebral_aqueduct","midbrain"],"#cbb58d","commissure pupille",CNS,"deep"),
"mammillary_bodies":("Corps mamillaires","Sous l'hypothalamus, en arrière de l'hypophyse","Participent aux circuits de la mémoire.","Deux petits noyaux arrondis de l'hypothalamus.","Ils reçoivent des fibres du fornix et envoient des fibres vers le thalamus.",["hypothalamus"],"#d58f9b","mémoire",CNS,"deep"),
"cerebral_peduncles":("Pédoncules cérébraux","Face avant du mésencéphale","Font descendre les fibres du cortex vers le tronc cérébral et la moelle épinière.",TRACT,"Ils prolongent vers le bas les fibres de la capsule interne.",["midbrain","pons"],"#dccaa8","mésencéphale",CNS,"deep"),
"optic_chiasm":("Chiasma optique","Sous l'hypothalamus, au-dessus de l'hypophyse","Croise une partie des fibres visuelles.",TRACT,"Les fibres venues de la moitié nasale de chaque rétine changent de côté. Chaque hémisphère reçoit ainsi la moitié opposée du champ visuel.",["pituitary","hypothalamus"],"#dcb84a","vision croisement",NERVES,"deep"),
"eyeballs":("Globes oculaires","Dans les orbites","Captent la lumière et forment l'image sur la rétine.","Paroi à trois couches autour de milieux transparents.","La lumière traverse la cornée, la pupille et le cristallin avant d'atteindre la rétine, qui la transforme en signaux nerveux.",["lacrimal_droit","lacrimal_gauche"],"#d8d6cf","œil yeux vision rétine",SENSES,"deep"),
"pineal":("Glande pinéale","Plan médian, en arrière du troisième ventricule","Sécrète la mélatonine, qui participe au rythme veille-sommeil.","Petite glande du diencéphale, aussi appelée épiphyse.","Sa sécrétion augmente à l'obscurité et diminue à la lumière.",["brain_ventricle_third"],"#a98bd0","épiphyse mélatonine sommeil",PINEAL,"deep"),
}
FEMININE={"insula","internal_capsule"}
NOTES={
"gyrus_frontal_inferior":"La source nomme cette pièce « accessory short gyrus », mais sa position et sa forme sont celles du gyrus frontal inférieur. Le nom français suit la position observée.",
"eyeballs":"Les deux yeux forment une seule pièce dans la source ; leurs structures internes ne sont pas séparées.",
"mammillary_bodies":"Les deux corps mamillaires forment une seule pièce dans la source.",
"cerebral_peduncles":"Les deux pédoncules forment une seule pièce dans la source.",
}

def enrich_v16(parts,expansions,part):
    receipt=json.loads((Path(__file__).resolve().parents[1]/"data/bodyparts3d_v16_sources.json").read_text())
    idx={p["id"]:p for p in parts}
    links={}
    def add(ident,key,name,entry,source,surface,system="nervous"):
        _,loc,func,structure,detail,related,color,aliases=entry
        part(ident,name,system,"Tête",loc,func,structure,[],source,"both")
        p=parts[-1]
        p.update(source_required=True,detail_only=not key.startswith(("optic_","eyeballs")),study_group="cortex" if surface else "brain",color=color,aliases=aliases+" "+" ".join(receipt["files"][i]["name"] for i in receipt["structures"][ident]),mesh_notes=NOTES.get(key,"Maillage indépendant de la structure identifiée dans BodyParts3D."))
        expansions[ident]=(source,detail)
        idx[ident]=p
        links[ident]=related
    for table,surface in ((CORTICAL,True),(DEEP,False)):
        for key,entry in table.items():
            source=NERVES if key.startswith("optic_") else CNS
            for side in ("droit","gauche"):
                adjective="droite" if side=="droit" and key in FEMININE else side
                add(f"{key}_{side}",key,f"{entry[0]} · {adjective}",entry,source,surface)
                idx[f"{key}_{side}"]["location"]+=" · côté "+side
                links[f"{key}_{side}"]=[(v[1:]+("_"+("right" if side=="droit" else "left") if v=="@brain_ventricle" else "_"+side)) if v.startswith("@") else v for v in entry[5]]
    for ident,entry in SINGLE.items():
        *body,source,place=entry
        add(ident,ident,entry[0],tuple(body),source,place=="surface","endocrine" if ident=="pineal" else "nervous")
    # The outer pieces already present in earlier versions join the surface region.
    for ident,color in (("occipital_lobe_droit","#d9c46c"),("occipital_lobe_gauche","#d9c46c")):
        idx[ident].update(study_group="cortex",color=color)
    for ident in ("midbrain","pons","medulla"): idx[ident]["surface"]=True
    # Fluid-filled cavities, not nervous tissue.
    for ident in ("brain_ventricle_right","brain_ventricle_left","brain_ventricle_third","brain_ventricle_fourth","cerebral_aqueduct"): idx[ident]["color"]="#6fa9cc"
    idx["brain"]["mesh_notes"]="Assemblage des pièces disponibles dans BodyParts3D : gyrus, lobes occipitaux, substance blanche et cervelet. Le tronc cérébral est affiché à côté, en trois pièces. Quelques parties du cortex manquent dans la source, dont le lobule pariétal supérieur et le dessous du lobe frontal : la substance blanche apparaît à leur place. Choisissez une région de l'encéphale pour étudier chaque pièce."
    links["brain"]=["cerebellum","cerebral_white_matter","corpus_callosum"]+[f"{key}_{side}" for key in CORTICAL for side in ("droit","gauche")]
    assert set(links)==set(receipt["structures"])
    for ident,targets in links.items():
        for target in targets:
            assert target in idx,(ident,target)
            for a,b in ((ident,target),(target,ident)):
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]: idx[a]["related"].append(b)
