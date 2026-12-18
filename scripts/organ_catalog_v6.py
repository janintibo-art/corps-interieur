"""Descriptions originales et liens de l'atlas V6, à relire médicalement.
Les formes de secours sont volontairement schématiques ; les GLB masculins
sont chargés par identifiant stable depuis le manifeste BodyParts3D.
"""

def enrich(parts, expansions, part, organ, ell, seg):
    CARD="20-5-circulatory-pathways"
    RESP="22-1-organs-and-structures-of-the-respiratory-system"
    NERV="13-2-the-central-nervous-system"
    DIG="23-5-the-small-and-large-intestines"
    ACCESS="23-6-accessory-organs-in-digestion-the-liver-pancreas-and-gallbladder"
    UR="25-2-gross-anatomy-of-urine-transport"
    PIT="17-3-the-pituitary-gland-and-hypothalamus"
    REPRO="27-1-anatomy-and-physiology-of-the-testicular-reproductive-system"
    def add(id,name,sys,reg,loc,func,structure,detail,shapes,src,aliases="",notes=""):
        part(id,name,sys,reg,loc,func,structure,shapes,src)
        parts[-1]["aliases"]=aliases
        if notes: parts[-1]["mesh_notes"]=notes
        expansions[id]=(src,detail)
    def tube(a,b,r):
        return [seg(a,b,r)]
    def oval(c,s):
        return [ell(c,s)]
    # Vessels: the source geometry represents the available portion, not the
    # entire vascular network. No volumes or dimensions are inferred from it.
    partial="Portion de vaisseau disponible dans la base ; le réseau complet et les petites branches ne sont pas représentés."
    add("vena_cava_superior","Veine cave supérieure","cardio","Thorax","Médiastin supérieur, à droite de l'aorte ascendante.",
        "Ramène au cœur le sang veineux de la tête, du cou et des membres supérieurs.",
        "Conduit veineux formé par la réunion des veines brachiocéphaliques.",
        "Rapports : débouche dans l'atrium droit. La veine azygos y rejoint le circuit veineux systémique.\nPhysiologie : son débit fluctue avec la respiration et les variations de pression thoracique.",
        tube([-.025,1.44,.015],[-.025,1.35,.025],.013),CARD,"VCS veine cave supérieure",partial)
    add("bronchi","Arbre bronchique","respiratory","Thorax","De la bifurcation trachéale aux ramifications intrapulmonaires.",
        "Distribue l'air inspiré vers les zones respiratoires et permet sa circulation en sens inverse à l'expiration.",
        "Bronches principales, lobaires puis segmentaires ; les ramifications distales deviennent des bronchioles.",
        "Architecture : les deux bronches principales gagnent les hiles pulmonaires. Les bronches lobaires correspondent aux lobes pulmonaires.\nTissus : les bronches comportent du cartilage, du muscle lisse et une muqueuse. La structure évolue vers les petites voies aériennes.",
        [seg([0,1.39,.015],[-.075,1.33,-.01],.011),seg([0,1.39,.015],[.075,1.33,-.01],.011)],RESP,"bronches arbre respiratoire",
        "Ramifications présentes dans la base ; les bronchioles microscopiques et alvéoles ne sont pas modélisées individuellement.")
    add("laryngeal_cartilage","Cartilage thyroïde du larynx","respiratory","Cou","À l'avant du larynx, au-dessus du cricoïde.",
        "Soutient et protège l'appareil laryngé, dont les plis vocaux.",
        "Deux lames cartilagineuses réunies en avant, avec des cornes supérieures et inférieures.",
        "Rapports : sa saillie antérieure correspond à la proéminence laryngée. Il fait partie du squelette cartilagineux du larynx ; il ne s'agit pas de la glande thyroïde.\nFonction : les articulations et muscles voisins participent à la mise en tension des plis vocaux.",
        oval([0,1.52,.04],[.052,.043,.028]),RESP,"larynx pomme d'Adam")
    add("pulmonary_arteries","Artères pulmonaires","cardio","Thorax","Du tronc pulmonaire vers les hiles et les poumons.",
        "Transportent le sang du ventricule droit vers les capillaires pulmonaires pour les échanges gazeux.",
        "Un réseau artériel se ramifie à proximité des conduits bronchiques.",
        "Circuit : le ventricule droit éjecte le sang dans le tronc pulmonaire, qui se divise vers les deux poumons.\nParticularité : ces artères transportent habituellement un sang relativement pauvre en oxygène ; le nom artère dépend du sens par rapport au cœur.",
        [seg([.005,1.37,.04],[-.09,1.33,-.02],.011),seg([.005,1.37,.04],[.09,1.33,-.02],.011)],CARD,"circulation pulmonaire artère",partial)
    add("pulmonary_veins","Veines pulmonaires","cardio","Thorax","Entre les poumons et l'atrium gauche.",
        "Ramènent au cœur le sang oxygéné dans les poumons.",
        "Branches veineuses intrapulmonaires réunies habituellement en quatre veines principales.",
        "Circuit : après les échanges gazeux, le sang quitte les capillaires alvéolaires et rejoint l'atrium gauche. Il passe ensuite dans le ventricule gauche.\nVariations : le nombre et la disposition des entrées veineuses peuvent varier.",
        [seg([-.09,1.30,0],[.01,1.34,.01],.009),seg([.09,1.30,0],[.01,1.34,.01],.009)],CARD,"circulation pulmonaire veine",partial)
    add("pituitary","Hypophyse","endocrine","Tête","Dans la selle turcique du sphénoïde, sous l'hypothalamus.",
        "Participe au contrôle de plusieurs glandes endocrines et à la régulation hormonale.",
        "Adénohypophyse antérieure et neurohypophyse postérieure.",
        "Régulation : l'adénohypophyse produit notamment des hormones agissant sur la croissance, la reproduction, la thyroïde et les surrénales.\nLa neurohypophyse libère l'ocytocine et la vasopressine, produites par des neurones hypothalamiques. La tige hypophysaire relie le système à l'hypothalamus.",
        oval([0,1.64,.025],[.015,.013,.012]),PIT,"glande pituitaire")
    add("thymus","Thymus","lymphatic","Thorax","Médiastin antérieur et supérieur, derrière le sternum.",
        "Permet la maturation et la sélection de lymphocytes T.",
        "Organe lymphoïde lobulé, organisé en cortex et médulla.",
        "Tissus : les lymphocytes immatures rencontrent des cellules stromales qui orientent leur maturation.\nÉvolution : la proportion de tissu fonctionnel se modifie avec l'âge. Le modèle correspond à la morphologie de référence, non à chaque âge.",
        oval([0,1.39,.075],[.075,.095,.035]),"21-1-anatomy-of-the-lymphatic-and-immune-systems","organe lymphoïde thymique")
    for id,name,loc,func,structure,detail,c,sz,alias in [
        ("midbrain","Mésencéphale","Partie supérieure du tronc cérébral, sous le diencéphale.","Intègre notamment des circuits moteurs et des réponses sensorielles.","Tectum, tegmentum et pédoncules cérébraux ; traversé par l'aqueduc cérébral.","Il relie le pont aux structures cérébrales supérieures. Les voies ascendantes et descendantes y côtoient des noyaux impliqués dans la motricité et les mouvements oculaires.",[0,1.61,-.015],[.035,.035,.035],"midbrain"),
        ("pons","Pont","Partie moyenne du tronc cérébral, devant le cervelet.","Relie notamment les voies cérébrales et cérébelleuses et participe à la régulation respiratoire.","Masse de fibres et de noyaux, située entre le mésencéphale et la moelle allongée.","Ses fibres transversales contribuent aux connexions avec le cervelet. Des noyaux associés aux nerfs crâniens participent à des fonctions motrices et sensitives.",[0,1.58,-.02],[.046,.029,.045],"protubérance annulaire pont de Varole"),
        ("medulla","Moelle allongée","Partie inférieure du tronc cérébral, en continuité avec la moelle épinière.","Intègre des fonctions automatiques essentielles et des réflexes.","Bulbe contenant des voies nerveuses, des noyaux et des centres de régulation.","Elle participe aux circuits qui contrôlent notamment la ventilation et l'activité cardiovasculaire. La décussation de nombreuses fibres motrices se situe dans cette région.",[0,1.55,-.03],[.026,.035,.028],"bulbe rachidien medulla oblongata")
    ]:
        add(id,name,"nervous","Tête",loc,func,structure,"Anatomie et rapports : "+detail,oval(c,sz),NERV,alias)
    for id,name,loc,detail,c,sz in [
        ("brain_ventricle_right","Ventricule latéral droit","À l'intérieur de l'hémisphère cérébral droit.","Communique avec le troisième ventricule par le foramen interventriculaire. Son volume représenté est celui d'une cavité, pas d'un organe solide.",[-.018,1.67,-.013],[.025,.035,.077]),
        ("brain_ventricle_left","Ventricule latéral gauche","À l'intérieur de l'hémisphère cérébral gauche.","Communique avec le troisième ventricule par le foramen interventriculaire. Son volume représenté est celui d'une cavité, pas d'un organe solide.",[.018,1.67,-.013],[.025,.035,.077]),
        ("brain_ventricle_third","Troisième ventricule","Cavité médiane du diencéphale.","Reçoit le liquide des ventricules latéraux, qui gagne le quatrième ventricule par l'aqueduc cérébral.",[0,1.655,-.005],[.009,.03,.028]),
        ("brain_ventricle_fourth","Quatrième ventricule","Entre le pont, la moelle allongée et le cervelet.","Communique avec les espaces sous-arachnoïdiens par des ouvertures et se prolonge vers le canal central de la moelle.",[0,1.59,-.04],[.024,.031,.023])
    ]:
        add(id,name,"nervous","Tête",loc,"Participe à la circulation du liquide cérébrospinal.","Cavité liquidienne du système ventriculaire.","Rapports : "+detail,oval(c,sz),NERV,"liquide cérébrospinal ventricules cerveau","Le maillage matérialise le volume de la cavité, non sa paroi.")
    for side,x in [("droit",-1),("gauche",1)]:
        fem="droite" if side=="droit" else "gauche"
        add("renal_artery_"+side,"Artère rénale "+fem,"cardio","Abdomen","Entre aorte abdominale et hile du rein "+side+".",
            "Assure l'apport sanguin artériel au rein.","Branche de l'aorte abdominale qui se ramifie au rein.",
            "Rapports : les branches rénales distribuent le sang aux régions du rein. La disposition des vaisseaux au hile varie selon les individus.",
            tube([0,1.12,-.025],[x*.072,1.12,-.045],.007),CARD,"artère rein",partial)
        add("renal_vein_"+side,"Veine rénale "+fem,"cardio","Abdomen","Entre le hile rénal et la veine cave inférieure, côté "+side+".",
            "Ramène le sang du rein vers le circuit veineux systémique.","Conduit veineux situé dans la région du pédicule rénal.",
            "Rapports : "+("la veine rénale droite rejoint la veine cave inférieure par un trajet habituellement court." if side=="droit" else "la veine rénale gauche traverse habituellement en avant de l'aorte pour rejoindre la veine cave inférieure."),
            tube([x*.072,1.1,-.04],[-.025,1.1,-.025],.006),CARD,"veine rein",partial)
        add("iliac_artery_"+side,"Artère iliaque commune "+fem,"cardio","Abdomen / bassin","Après la bifurcation terminale de l'aorte, côté "+side+".",
            "Distribue le sang artériel vers le bassin et le membre inférieur.","Se divise en artères iliaques interne et externe.",
            "Rapports : l'iliaque interne alimente principalement les territoires pelviens. L'iliaque externe se poursuit vers le membre inférieur.",
            tube([0,.98,-.035],[x*.06,.89,-.035],.007),CARD,"iliaque primitive",partial)
        add("carotid_"+side,"Artère carotide commune "+fem,"cardio","Cou / thorax","Région cervicale, côté "+side+".",
            "Conduit le sang destiné à la tête et au cou.","Se divise en carotides interne et externe.",
            "Origine : "+("provient habituellement du tronc brachiocéphalique." if side=="droit" else "naît habituellement de l'arc aortique.")+" La carotide interne contribue à l'irrigation de l'encéphale ; l'externe dessert notamment la face.",
            tube([x*.018,1.42,.015],[x*.025,1.56,.012],.006),CARD,"carotide primitive",partial)
        add("subclavian_artery_"+side,"Artère subclavière "+fem,"cardio","Cou / thorax","Sous la clavicule, à la transition thorax-membre supérieur, côté "+side+".",
            "Apporte le sang artériel au membre supérieur et à des territoires cervicaux.","Se poursuit par l'artère axillaire au bord latéral de la première côte.",
            "Origine : "+("provient habituellement du tronc brachiocéphalique." if side=="droit" else "naît habituellement de l'arc aortique.")+" Certaines branches participent également à la vascularisation du cou et de la circulation vertébrobasilaire.",
            tube([x*.02,1.43,.015],[x*.15,1.44,.01],.006),CARD,"artère sous-clavière",partial)
    for id,name,loc,func,detail,c in [
        ("celiac_trunk","Tronc cœliaque","Départ antérieur de l'aorte abdominale, sous le diaphragme.","Irrigue des territoires digestifs supérieurs par ses branches.","Donne classiquement les artères gastrique gauche, splénique et hépatique commune. Leur répartition participe à la vascularisation de l'estomac, de la rate, du foie et d'une partie du pancréas.",[0,1.16,.005]),
        ("mesenteric_superior","Artère mésentérique supérieure","Départ antérieur de l'aorte abdominale, sous le tronc cœliaque.","Irrigue une grande partie de l'intestin grêle et du côlon proximal.","Ses branches rejoignent le mésentère et forment des arcades. Elles desservent notamment le jéjunum, l'iléon et une partie du gros intestin.",[0,1.12,.01]),
        ("mesenteric_inferior","Artère mésentérique inférieure","Départ antérieur de la partie inférieure de l'aorte abdominale.","Irrigue surtout les territoires coliques distaux et le rectum supérieur.","Ses branches comprennent notamment l'artère colique gauche, les artères sigmoïdiennes et l'artère rectale supérieure.",[0,1.03,.005])
    ]:
        add(id,name,"cardio","Abdomen",loc,func,"Branche viscérale de l'aorte abdominale.","Rapports : "+detail,tube([c[0],c[1],c[2]-.03],[c[0],c[1]-.02,c[2]+.025],.006),CARD,"artère digestive",partial)
    idx={p["id"]:p for p in parts}
    for id in ["vena_cava","vena_cava_superior","pulmonary_veins","renal_vein_droit","renal_vein_gauche"]:
        idx[id]["color_role"]="vein"
    for id in ["aorta","pulmonary_arteries","celiac_trunk","mesenteric_superior","mesenteric_inferior"]+[prefix+"_"+side for prefix in ("renal_artery","iliac_artery","carotid","subclavian_artery") for side in ("droit","gauche")]:
        idx[id]["color_role"]="artery"
    # Avoid calling the colon mesh the whole large intestine.
    idx["colon"].update(name="Côlon",aliases="gros intestin colon ascendant transverse descendant sigmoïde",
        structure="Côlon ascendant, transverse, descendant et sigmoïde ; le rectum et le cæcum sont d'autres segments du gros intestin.")
    idx["aorta"]["region"]="Thorax / abdomen"
    idx["vena_cava"]["region"]="Abdomen / thorax"
    for id in ["aorta","vena_cava"]:
        idx[id]["mesh_notes"]=partial
    idx["lung_droit"]["mesh_notes"]="Assemblage des trois lobes droits ; voies aériennes et vaisseaux consultables séparément."
    idx["lung_gauche"]["mesh_notes"]="Assemblage des deux lobes gauches ; voies aériennes et vaisseaux consultables séparément."
    idx["small_intestine"]["mesh_notes"]="Assemblage du duodénum, du jéjunum et de l'iléon. Les parois microscopiques ne sont pas représentées."
    idx["pancreas"]["mesh_notes"]="Maillage de la portion pancréatique nommée dans BodyParts3D ; les canaux et îlots ne sont pas séparés."
    idx["colon"]["mesh_notes"]="Maillage de la portion colique de BodyParts3D ; l'appendice et le rectum sont séparés."
    idx["thymus"]["mesh_notes"]="Assemblage des lobes droit et gauche de la source."
    idx["aorta"]["mesh_notes"]="Assemblage de l'aorte ascendante, de l'arc et de l'aorte descendante disponibles ; branches présentées séparément."
    idx["midbrain"]["mesh_notes"]="Maillage de la portion mésencéphalique nommée dans la source."
    idx["brain"]["aliases"]="cerveau encéphale"
    idx["spinal"]["aliases"]="moelle spinale moelle épinière"
    idx["pancreas"]["aliases"]="glande pancréatique"
    idx["testis_droit"]["region"]="Bassin"
    idx["testis_gauche"]["region"]="Bassin"
    expansions.update({
        "aorta":(CARD,"Trajet : débute à la sortie du ventricule gauche. L'aorte ascendante se prolonge par l'arc, puis l'aorte descendante thoracique et abdominale.\nBranches : les artères coronaires alimentent le cœur ; les branches de l'arc desservent notamment tête et membres supérieurs. Les branches abdominales alimentent viscères et membres inférieurs."),
        "vena_cava":(CARD,"Trajet : remonte à droite de l'aorte, reçoit notamment les veines rénales et hépatiques et franchit le diaphragme pour atteindre l'atrium droit.\nFonction : assure le retour veineux systémique des territoires inférieurs. La pression et le calibre varient avec la respiration."),
        "trachea":(RESP,"Architecture : le conduit trachéal possède des anneaux cartilagineux incomplets en arrière, reliés par des tissus conjonctifs. Une muqueuse ciliée aide à évacuer les particules.\nRapports : placée devant l'œsophage, elle descend dans le thorax et se divise en deux bronches principales."),
        "pancreas":(ACCESS,"Architecture : tête dans la courbure du duodénum, corps transversal et queue tournée vers la rate.\nFonction exocrine : les acini sécrètent des enzymes, acheminées par des canaux jusqu'au duodénum.\nFonction endocrine : les îlots produisent notamment insuline et glucagon, qui participent à la régulation de la glycémie."),
        "small_intestine":(DIG,"Divisions : le duodénum reçoit le contenu gastrique et les sécrétions biliaires et pancréatiques. Le jéjunum puis l'iléon constituent les anses mobiles.\nTissus : les replis, villosités et microvillosités augmentent la surface d'échange avec le contenu intestinal.\nFonction : digestion finale, absorption des nutriments et transport vers le gros intestin."),
        "colon":(DIG,"Trajet : l'ascendant monte à droite, le transverse traverse l'abdomen, le descendant descend à gauche et le sigmoïde rejoint le rectum.\nStructure : les bandelettes musculaires et les haustrations contribuent à sa morphologie.\nFonction : absorbe de l'eau et des électrolytes ; son microbiote transforme une partie des substances non digérées."),
        "stomach":("23-4-the-stomach","Architecture : cardia, fundus, corps et région pylorique. La paroi comporte des couches musculaires qui brassent le contenu.\nMuqueuse : sécrète notamment du mucus, de l'acide et des précurseurs enzymatiques.\nLe pylore régule le passage du contenu vers le duodénum."),
        "gallbladder":(ACCESS,"Architecture : fond, corps et col qui se prolonge par le conduit cystique.\nFonction : concentre la bile produite par le foie. Lors de la digestion, sa contraction contribue à l'arrivée de bile dans le duodénum."),
        "spleen":("21-1-anatomy-of-the-lymphatic-and-immune-systems","La pulpe rouge participe au retrait de cellules sanguines vieillissantes. La pulpe blanche contient des cellules immunitaires organisées autour de vaisseaux.\nRapports : sous la coupole diaphragmatique gauche, à proximité de l'estomac et de la queue du pancréas."),
        "bladder":(UR,"Architecture : la paroi comporte notamment le détrusor, muscle lisse participant à la vidange. Les deux uretères débouchent dans la région du trigone.\nFonction : la vessie se distend pendant le remplissage ; des circuits nerveux coordonnent stockage et miction."),
        "brain":(NERV,"Ensemble : l'encéphale comprend notamment les hémisphères cérébraux, le diencéphale, le tronc cérébral et le cervelet.\nOrganisation : la substance grise contient notamment des corps cellulaires ; la substance blanche comporte surtout des faisceaux d'axones.\nLes cavités ventriculaires contiennent du liquide cérébrospinal. Le modèle d'ensemble reste schématique."),
        "spinal":(NERV,"Architecture : la substance grise centrale est entourée de substance blanche organisée en voies ascendantes et descendantes.\nFonction : transmet les informations entre encéphale et corps et participe aux réflexes. Les racines dorsales et ventrales rejoignent les nerfs spinaux."),
        "thyroid":("17-4-the-thyroid-gland","Deux lobes de part et d'autre de la trachée sont habituellement reliés par un isthme.\nLes follicules thyroïdiens contiennent du colloïde. Les hormones thyroïdiennes participent à la régulation du métabolisme ; d'autres cellules sécrètent la calcitonine."),
        "prostate":(REPRO,"Architecture : glande entourant le début de l'urètre, sous la vessie. Elle comporte du tissu glandulaire et fibromusculaire.\nFonction : sécrète une partie du liquide séminal ; les conduits prostatiques débouchent dans l'urètre."),
        "uterus":("27-2-anatomy-and-physiology-of-the-ovarian-reproductive-system","Architecture : fond, corps et col utérin. La muqueuse endométriale évolue au cours du cycle ; le myomètre forme une couche musculaire épaisse.\nRapports : situé habituellement entre la vessie en avant et le rectum en arrière."),
    })
    for side in ("droit","gauche"):
        expansions["ureter_"+side]=(UR,"Trajet : relie le pelvis rénal à la vessie en passant dans le rétro-péritoine puis le bassin.\nStructure : un revêtement urothélial et une paroi musculaire permettent le transport de l'urine par contractions péristaltiques. L'entrée oblique dans la vessie contribue à limiter le reflux.")
        expansions["testis_"+side]=(REPRO,"Architecture : les tubes séminifères participent à la production des spermatozoïdes ; les cellules interstitielles produisent la testostérone.\nRapports : les conduits se prolongent vers l'épididyme, où les spermatozoïdes poursuivent leur maturation.")
        expansions["ovary_"+side]=("27-2-anatomy-and-physiology-of-the-ovarian-reproductive-system","Architecture : les follicules se développent dans le cortex ovarien ; la région médullaire contient notamment des vaisseaux.\nFonction : maturation ovocytaire et sécrétion hormonale au cours du cycle.")
    # Reciprocal relationships make exploration independent of search and
    # visible layers. Runtime filters out incompatible sex/source entries.
    graph={}
    def link(a,*bs):
        for b in bs:
            assert a in idx and b in idx and a!=b,(a,b)
            if b not in graph.setdefault(a,[]): graph[a].append(b)
            if a not in graph.setdefault(b,[]): graph[b].append(a)
    link("heart","aorta","vena_cava","vena_cava_superior","pulmonary_arteries","pulmonary_veins")
    link("lung_droit","trachea","bronchi","pulmonary_arteries","pulmonary_veins")
    link("lung_gauche","trachea","bronchi","pulmonary_arteries","pulmonary_veins")
    link("trachea","laryngeal_cartilage","bronchi","thyroid","esophagus")
    link("esophagus","stomach");link("stomach","liver","pancreas","small_intestine","spleen")
    link("liver","gallbladder","vena_cava","celiac_trunk")
    link("gallbladder","small_intestine");link("pancreas","small_intestine","celiac_trunk")
    link("small_intestine","colon","mesenteric_superior");link("colon","appendix","rectum_organ","mesenteric_inferior","mesenteric_superior")
    link("rectum_organ","bladder","uterus","prostate");link("bladder","prostate","uterus")
    link("brain","midbrain","pons","medulla","pituitary","brain_ventricle_right","brain_ventricle_left","brain_ventricle_third","brain_ventricle_fourth")
    link("midbrain","pons","brain_ventricle_third","brain_ventricle_fourth");link("pons","medulla");link("medulla","spinal")
    link("brain_ventricle_right","brain_ventricle_third");link("brain_ventricle_left","brain_ventricle_third");link("brain_ventricle_third","brain_ventricle_fourth")
    link("pituitary","thyroid","adrenal_droit","adrenal_gauche","testis_droit","testis_gauche","ovary_droit","ovary_gauche")
    link("thymus","heart","sternum")
    link("aorta","celiac_trunk","mesenteric_superior","mesenteric_inferior")
    for side in ("droit","gauche"):
        link("kidney_"+side,"ureter_"+side,"renal_artery_"+side,"renal_vein_"+side,"adrenal_"+side)
        link("ureter_"+side,"bladder");link("renal_artery_"+side,"aorta");link("renal_vein_"+side,"vena_cava")
        link("aorta","iliac_artery_"+side,"carotid_"+side,"subclavian_artery_"+side)
        link("uterus","ovary_"+side);link("prostate","testis_"+side)
    for id,ids in graph.items(): idx[id]["related"]=ids
