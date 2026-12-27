"""V37 : les trois rubriques de la V34 pour les muscles. Voir fuller_catalog_v37.py."""
CUFF="Avec l'âge, son tendon peut s'user ou se déchirer. Une douleur de l'épaule la nuit, ou un bras qui se lève mal, doit faire consulter."
ELBOW_IN="Des gestes répétés peuvent irriter son attache au coude : c'est l'épicondylite médiale, ou golf elbow."
ELBOW_OUT="Des gestes répétés peuvent irriter son attache au coude : c'est l'épicondylite, ou tennis elbow. Alléger le geste, puis renforcer peu à peu, aide."
TENDON="Un doigt qui ne se plie plus après une coupure, même petite, peut avoir un tendon coupé. Il faut consulter le jour même."
EXTEND="Un doigt qui ne se tend plus après une coupure doit être examiné le jour même."
THENAR="Dans le syndrome du canal carpien, ce muscle peut maigrir et la main s'endort la nuit. Une attelle ou une petite opération soulage."
ULNAR="Il dépend du nerf ulnaire. Si ce nerf est serré au coude ou au poignet, la main perd de la force et le petit doigt s'endort."
GROIN="C'est un muscle souvent touché chez les footballeurs. Une douleur à l'aine pendant l'effort demande du repos, puis une reprise progressive."
HIP="S'il est faible, le bassin penche à chaque pas. Des exercices simples le renforcent."
DEEP="Il est rarement blessé seul, car il est profond et bien protégé."
SHIN="Une jambe très tendue, dure et de plus en plus douloureuse après un choc ou un effort est une urgence."
ANKLE="Après une entorse de la cheville, le faire travailler réduit le risque de recommencer."
CALF="Un mollet gonflé, chaud et douloureux d'un seul côté peut être une phlébite. Il faut consulter le jour même."
ARCH="Une douleur sous le pied le matin passe souvent en étirant le mollet et la plante."
SOLE="Marcher parfois pieds nus sur un sol sûr le fait travailler."
STRAIN="Une douleur soudaine pendant un effort peut être une déchirure. Il faut arrêter, refroidir la zone et consulter si la marche est difficile."
POSTURE="Rester longtemps assis sans bouger peut le rendre raide et douloureux. Changer souvent de position soulage."
BACK="Le mal de dos simple guérit souvent en quelques semaines. Rester actif aide plus que rester au lit."
BELLY="Une boule sur le ventre qui sort à l'effort peut être une hernie. Si elle devient dure et très douloureuse, c'est une urgence."
FACE="Un côté du visage qui ne bouge plus d'un coup peut être un AVC. Il faut appeler le 15 ou le 112, même si ce n'est parfois qu'une paralysie bénigne du nerf facial."
SMILE="Dans une paralysie du nerf facial, ce côté ne bouge plus. Si cela arrive d'un coup, il faut appeler le 15 ou le 112."
JAW="Serrer ou grincer des dents la nuit peut le rendre douloureux. Une gouttière faite par un dentiste protège les dents."
NECK="Une contracture peut donner un torticolis. Il passe en général en quelques jours, avec de la chaleur et des mouvements doux."
SWALLOW="Avaler de travers souvent, surtout avec l'âge, doit être signalé à un médecin."
HEADACHE="Sa tension peut accompagner un mal de tête. Un mal de tête brutal et très violent est une urgence."
PELVIC="Des exercices avec une sage-femme ou un kinésithérapeute le renforcent, en cas de fuites urinaires ou après un accouchement."
BREATH="Voir la peau se creuser entre les côtes à chaque respiration est un signe de détresse. Il faut appeler le 15 ou le 112."
# clé : comment ça marche, repères, à savoir pour la santé
TEXTS={
# épaule et bras
"deltoid":("Ses trois parties peuvent agir seules : l'avant lève le bras devant, le milieu sur le côté, l'arrière le tire en arrière.","Il donne sa forme ronde à l'épaule. C'est un endroit habituel pour les vaccins.","Après une épaule déboîtée, il peut perdre sa force si son nerf, le nerf axillaire, a souffert."),
"biceps":("Il est le plus fort quand la paume est tournée vers le haut. Il aide aussi à visser.","Son nom veut dire deux têtes.","Une boule qui apparaît dans le bras après un craquement peut être un tendon rompu. Au coude, il faut consulter vite."),
"triceps":("Il tend le coude et se relâche quand le biceps travaille. Les deux sont opposés.","Ses trois chefs forment la plus grande partie du volume du bras.","Le réflexe du triceps, au coude, teste le nerf radial et la moelle vers C7."),
"pectoralis":("Il ramène le bras vers l'avant, comme pour serrer quelqu'un ou pousser une porte.","Il forme le devant de l'aisselle.","Il peut se rompre au développé couché, avec une douleur vive et un bleu. Il faut consulter vite."),
"latissimus":("Il tire le bras vers le bas et vers l'arrière, comme pour grimper ou nager.","C'est le muscle le plus large du corps.","Les chirurgiens l'utilisent parfois pour reconstruire un sein."),
"muscle_supraspinatus":("Il garde la tête de l'humérus au centre pendant que le deltoïde lève le bras.","Son tendon passe dans un espace étroit, sous un os.",CUFF),
"muscle_infraspinatus":("Il tourne le bras vers l'extérieur, comme pour armer un lancer.","Il couvre presque tout l'arrière de la scapula.",CUFF),
"muscle_teres_minor":("Il freine le bras à la fin d'un lancer.","C'est le plus petit des quatre muscles de la coiffe, ou presque. Il dépend du nerf axillaire.",CUFF),
"muscle_subscapularis":("Il tourne le bras vers l'intérieur, par exemple pour mettre la main dans le dos.","Il est caché entre la scapula et les côtes. C'est le plus puissant de la coiffe.",CUFF),
"muscle_teres_major":("Il aide le grand dorsal à tirer le bras vers le bas.","Il ne fait pas partie de la coiffe, malgré son voisinage.","Il est parfois blessé chez les lanceurs."),
"muscle_coracobrachialis":("Il ramène le bras près du corps et l'aide à avancer.","Un nerf, le musculocutané, le traverse en général.",DEEP),
"muscle_brachialis":("Il plie le coude dans toutes les positions de la main. C'est lui le plus fort pour ce geste.","Il est caché sous le biceps.","Après un gros choc sur ce muscle, il vaut mieux ne pas le masser : du tissu osseux peut parfois s'y former."),
"muscle_anconeus":("Il aide à tendre le coude et le stabilise quand on tourne l'avant-bras.","C'est un petit triangle, à l'arrière du coude.",DEEP),
# avant-bras
"muscle_pronator_teres":("Il fait tourner le radius : la paume se tourne vers le bas.","Le nerf médian passe en général entre ses deux chefs.","Il peut serrer ce nerf et endormir la main, mais le canal carpien est une cause bien plus fréquente."),
"muscle_flexor_carpi_radialis":("Il plie le poignet et le penche du côté du pouce.","Son tendon est un repère : le pouls se prend juste à côté.",ELBOW_IN),
"muscle_palmaris_longus":("Il tend la peau et le tissu fibreux de la paume.","Il manque chez environ 15 % des personnes, sans aucune gêne. On voit son tendon en joignant le pouce et le petit doigt.","Les chirurgiens prennent parfois son tendon pour en réparer un autre."),
"muscle_flexor_carpi_ulnaris":("Il plie le poignet et le penche du côté du petit doigt, comme pour donner un coup de marteau.","Le pisiforme est placé dans son tendon.",ELBOW_IN),
"muscle_flexor_digitorum_superficialis":("Il plie le milieu des doigts. Chaque doigt peut agir assez librement.","Ses tendons se fendent en deux pour laisser passer ceux du fléchisseur profond.",TENDON),
"muscle_flexor_digitorum_profundus":("Lui seul plie le bout des doigts. Il sert à serrer fort.","Il travaille avec deux nerfs : le médian et l'ulnaire.",TENDON),
"muscle_flexor_pollicis_longus":("Il plie le bout du pouce, pour pincer.","Son tendon passe dans le canal carpien.","Un pouce qui se bloque puis se déplie d'un coup est un doigt à ressaut. Cela se soigne."),
"muscle_pronator_quadratus":("Il tourne la paume vers le bas et serre les deux os de l'avant-bras.","Il est carré et plat, juste au-dessus du poignet.",DEEP),
"muscle_brachioradialis":("Il plie le coude surtout quand le pouce est en haut, comme pour boire un verre.","C'est la masse charnue que l'on voit en haut de l'avant-bras.","Le réflexe à son tendon teste la moelle vers C6."),
"muscle_extensor_carpi_radialis_longus":("Il relève le poignet. Sans cela, les doigts serrent mal.","Il va jusqu'à la base du deuxième métacarpien.",ELBOW_OUT),
"muscle_extensor_carpi_radialis_brevis":("Il garde le poignet droit pendant qu'on serre un objet.","Il va jusqu'à la base du troisième métacarpien.","C'est le muscle le plus souvent en cause dans le tennis elbow. Alléger le geste, puis renforcer peu à peu, aide."),
"muscle_extensor_digitorum":("Il tend les quatre doigts en même temps.","Ses tendons se voient sur le dos de la main. De petits ponts les relient.",EXTEND),
"muscle_extensor_digiti_minimi":("Il permet de tendre le petit doigt tout seul.","Il est fin et longe l'extenseur des doigts.",EXTEND),
"muscle_extensor_carpi_ulnaris":("Il relève le poignet et le penche du côté du petit doigt.","Son tendon glisse dans une gouttière de l'ulna.","Une douleur du poignet, côté petit doigt, est fréquente au tennis et au golf."),
"muscle_supinator":("Il tourne la paume vers le haut, surtout quand le geste est lent.","Une branche du nerf radial le traverse.","Si cette branche est serrée, les doigts se tendent mal."),
"muscle_abductor_pollicis_longus":("Il écarte le pouce de la main.","Son tendon forme un bord du creux à la base du pouce, la tabatière anatomique.","Une douleur à la base du pouce, fréquente chez les jeunes parents qui portent un bébé, est souvent une tendinite de De Quervain."),
"muscle_extensor_pollicis_brevis":("Il tend la base du pouce.","Il partage la même gaine que le long abducteur du pouce.","Cette gaine peut s'enflammer : c'est la tendinite de De Quervain. Le repos et une attelle aident."),
"muscle_extensor_pollicis_longus":("Il tend le bout du pouce, comme pour faire signe que tout va bien.","Il forme l'autre bord de la tabatière anatomique et tourne autour d'une bosse du radius.","Son tendon peut se rompre quelques semaines après une fracture du poignet. Le bout du pouce ne se tend plus."),
"muscle_extensor_indicis":("Il permet de tendre l'index seul, pour montrer.","Son tendon longe celui de l'extenseur des doigts.","Les chirurgiens l'utilisent parfois pour remplacer un tendon du pouce."),
# main
"muscle_abductor_pollicis_brevis":("Il éloigne le pouce de la paume.","C'est le plus superficiel des muscles à la base du pouce.",THENAR),
"muscle_flexor_pollicis_brevis":("Il plie la base du pouce.","Il a en général deux parties, avec deux nerfs différents.",THENAR),
"muscle_opponens_pollicis":("Il fait tourner le premier métacarpien. Le pouce peut alors toucher le bout des autres doigts.","Il est caché sous le court abducteur.",THENAR),
"muscle_adductor_pollicis":("Il ramène le pouce contre la main. Il sert à tenir une feuille ou une clé.","Il est en éventail, au fond de la paume.",ULNAR),
"muscle_abductor_digiti_minimi":("Il écarte le petit doigt, par exemple pour ouvrir grand la main au piano.","Il forme le bord charnu de la main.",ULNAR),
"muscle_flexor_digiti_minimi_brevis":("Il plie la base du petit doigt.","Il manque chez certaines personnes, sans gêne.",ULNAR),
"muscle_opponens_digiti_minimi":("Il amène le petit doigt vers le pouce et creuse la paume.","Il est le plus profond des trois muscles du petit doigt.",ULNAR),
"muscle_lumbricals":("Ils plient la base des doigts tout en tendant leur bout, comme pour tenir un livre.","Ils partent d'un tendon, et non d'un os. Il y en a quatre.","Ils contiennent beaucoup de capteurs, utiles pour les gestes fins."),
"muscle_palmar_interossei":("Ils serrent les doigts les uns contre les autres.","On en décrit trois ou quatre. Le majeur n'en a pas.",ULNAR),
"muscle_dorsal_interossei":("Ils écartent les doigts.","Il y en a quatre. Le premier forme la bosse entre le pouce et l'index.",ULNAR),
# hanche et cuisse
"gluteus":("Il pousse le corps vers le haut, pour monter un escalier, courir ou se lever. En marche lente, il travaille peu.","C'est le muscle le plus gros du corps.","Rester longtemps assis l'affaiblit. Monter les escaliers est un bon exercice."),
"muscle_gluteus_medius":("Quand on lève un pied, il tient le bassin droit du côté de l'autre jambe.","Il est en partie caché sous le grand glutéal. On fait des piqûres dans sa partie haute.",HIP+" Une douleur sur le côté de la hanche vient souvent de son tendon."),
"muscle_gluteus_minimus":("Il aide le moyen glutéal à tenir le bassin et la hanche.","C'est le plus petit et le plus profond des trois fessiers.",HIP),
"muscle_piriformis":("Il tourne la cuisse vers l'extérieur quand la hanche est droite.","Le nerf sciatique passe en général juste dessous.","Il peut parfois irriter ce nerf et donner une douleur dans la fesse, qui ressemble à une sciatique."),
"muscle_obturator_internus":("Il sort du bassin en tournant à angle droit autour d'un os.","Il forme une partie de la paroi du bassin.",DEEP),
"muscle_obturator_externus":("Il tourne la cuisse vers l'extérieur et serre la hanche dans sa cavité.","Il couvre l'extérieur du grand trou du bassin.",DEEP),
"muscle_gemellus_superior":("Il aide l'obturateur interne et garde la hanche en place.","Il est juste au-dessus du tendon de l'obturateur interne.",DEEP),
"muscle_gemellus_inferior":("Il aide l'obturateur interne et garde la hanche en place.","Il est juste au-dessous du tendon de l'obturateur interne.",DEEP),
"muscle_quadratus_femoris":("Il tourne la cuisse vers l'extérieur et la ramène un peu.","Il est plat et carré, sous les jumeaux.","Il est parfois pincé entre le bassin et le fémur, ce qui fait mal à la fesse."),
"muscle_tensor_fasciae_latae":("Il tend une longue bande fibreuse, qui descend jusqu'au genou et le stabilise.","Il est à l'avant de la hanche, à la hauteur d'une poche de pantalon.","Cette bande peut frotter au genou chez les coureurs. Réduire la distance et renforcer la hanche aident."),
"muscle_iliacus":("Il lève la cuisse avec le grand psoas.","Il tapisse l'intérieur de l'os du bassin.",POSTURE),
"muscle_psoas_major":("Il lève la cuisse pour marcher. Jambes fixes, il redresse le tronc quand on est couché.","Il relie directement la colonne à la jambe.",POSTURE+" Une infection peut s'y loger : fièvre et cuisse qui ne se tend plus doivent faire consulter vite."),
"muscle_sartorius":("Il plie la hanche et le genou et tourne la cuisse, comme pour s'asseoir en tailleur.","C'est le muscle le plus long du corps.","Son tendon, à l'intérieur du genou, peut s'irriter avec deux tendons voisins."),
"quadriceps":("Il tend le genou et retient le corps quand on descend un escalier.","Il a quatre chefs. C'est l'un des muscles les plus puissants du corps.","Il fond vite quand on ne bouge plus. Se lever plusieurs fois d'une chaise l'entretient, même à un âge avancé."),
"hamstrings":("Ils plient le genou et freinent la jambe quand on court.","Ce groupe comprend le biceps fémoral, le semi-tendineux et le semi-membraneux.",STRAIN),
"muscle_pectineus":("Il ramène la cuisse et aide à la lever.","Il est plat et court, tout en haut de la cuisse.",GROIN),
"muscle_adductor_brevis":("Il ramène la cuisse vers le milieu.","Il est entre le long et le grand adducteur.",GROIN),
"muscle_adductor_longus":("Il ramène la cuisse et aide à la lever au début du pas.","On sent son tendon dans le pli de l'aine.","C'est l'adducteur le plus souvent blessé. "+GROIN),
"muscle_adductor_magnus":("Il ramène la cuisse. Sa partie arrière la tire aussi en arrière.","C'est le plus grand des adducteurs. L'artère de la cuisse le traverse pour aller derrière le genou.",GROIN),
"muscle_gracilis":("Il ramène la cuisse et aide à plier le genou.","Il est long et mince, à l'intérieur de la cuisse.","Les chirurgiens prennent parfois son tendon pour refaire un ligament croisé."),
# jambe
"gastrocnemius":("Il soulève le talon, pour marcher vite ou sauter.","Ses deux chefs forment le galbe du mollet. Il rejoint le tendon d'Achille.","Un claquement dans le mollet ou à la cheville, comme un coup de pied, peut être une rupture. Il faut consulter le jour même."),
"muscle_soleus":("Il travaille longtemps sans se fatiguer. Il empêche le corps de tomber vers l'avant.","En se contractant, il pousse aussi le sang des veines vers le cœur.",CALF),
"muscle_plantaris":("Il aide très peu le mollet. Il renseigne surtout sur la position.","Son ventre est tout petit, mais son tendon est très long. Il manque chez certaines personnes.","Les chirurgiens prennent parfois son tendon, sans gêne pour la marche."),
"muscle_popliteus":("Il déverrouille le genou droit, juste avant qu'il plie.","C'est un petit triangle, au fond du creux du genou.","Il peut faire mal chez ceux qui courent en descente."),
"muscle_tibialis_anterior":("Il relève le pied, pour ne pas buter, et freine sa descente à chaque pas.","On le sent juste à côté de l'arête du tibia.",SHIN),
"muscle_extensor_hallucis_longus":("Il relève le gros orteil.","Son tendon se voit bien sur le dessus du pied.","Un gros orteil qui ne se relève plus peut venir du nerf L5, dans une sciatique. Il faut consulter vite."),
"muscle_extensor_digitorum_longus":("Il relève les quatre petits orteils et le pied.","Ses quatre tendons s'ouvrent en éventail sur le pied.","Des lacets trop serrés peuvent irriter ses tendons."),
"muscle_fibularis_tertius":("Il relève le bord externe du pied.","Il est propre à l'être humain, ou presque, et manque chez certaines personnes.",ANKLE),
"muscle_fibularis_longus":("Il tourne la plante vers l'extérieur et soutient la voûte.","Son tendon passe sous le pied, du bord externe jusqu'au gros orteil.",ANKLE),
"muscle_fibularis_brevis":("Il tourne la plante vers l'extérieur et protège des entorses.","Il s'attache à la base du cinquième métatarsien.",ANKLE),
"muscle_flexor_hallucis_longus":("Il plie le gros orteil et pousse le corps à la fin du pas.","Il est puissant, car il lance le pas.","Les danseurs sur pointes ont souvent mal à son tendon, derrière la cheville."),
"muscle_flexor_digitorum_longus":("Il plie les petits orteils et les colle au sol.","Son tendon croise celui du gros orteil sous le pied.",SHIN),
"muscle_tibialis_posterior":("Il tient la voûte du pied et tourne la plante vers l'intérieur.","C'est le plus profond du mollet.","Quand son tendon s'use, le pied s'aplatit peu à peu et fait mal à l'intérieur de la cheville. Il faut consulter tôt."),
# pied
"muscle_abductor_hallucis":("Il écarte le gros orteil et soutient la voûte.","Il forme le bord interne du pied.","Il s'affaiblit souvent avec un oignon. "+SOLE),
"muscle_flexor_digitorum_brevis":("Il plie les petits orteils.","Il est juste au-dessus du fascia plantaire.",ARCH),
"muscle_abductor_digiti_minimi_foot":("Il écarte le petit orteil et soutient le bord externe.","Il va du talon au petit orteil.",SOLE),
"muscle_flexor_digiti_minimi_brevis_foot":("Il plie la base du petit orteil.","Il est couché le long du cinquième métatarsien.",SOLE),
"muscle_flexor_hallucis_brevis":("Il plie la base du gros orteil quand on pousse.","Ses deux tendons contiennent chacun un petit os, les sésamoïdes.","Ces petits os peuvent faire mal après beaucoup de course ou de danse."),
"muscle_adductor_hallucis":("Il rapproche le gros orteil des autres et tient l'avant du pied.","Il a une partie oblique et une partie en travers.","Dans l'hallux valgus, il tire l'orteil du mauvais côté."),
"muscle_extensor_digitorum_brevis":("Il aide à relever les orteils du milieu.","C'est la petite masse molle sur le dessus du pied, devant la cheville.","Après une entorse, son gonflement ressemble à une bosse."),
"muscle_extensor_hallucis_brevis":("Il aide à relever la base du gros orteil.","C'est la partie interne du court extenseur des orteils.",DEEP),
"muscle_quadratus_plantae":("Il redresse la traction oblique du long fléchisseur : les orteils se plient droit.","Il part du talon et s'attache sur un tendon.",ARCH),
"muscle_dorsal_interossei_foot":("Ils écartent les orteils et stabilisent l'avant du pied.","Il y en a quatre, entre les métatarsiens.",SOLE),
**{f"muscle_lumbrical_foot_{n}":("Il plie la base de l'orteil et garde son bout tendu, bien à plat.",fact,"Quand ces petits muscles sont faibles, les orteils peuvent se mettre en griffe. Il faut alors des chaussures assez larges.") for n,fact in ((1,"Il dépend du nerf plantaire médial, contrairement aux trois autres."),(2,"Il naît entre deux tendons du long fléchisseur."),(3,"Il va vers le quatrième orteil."),(4,"Il va vers le petit orteil."))},
**{f"muscle_plantar_interosseous_{n}":("Il ramène l'orteil vers le deuxième, qui sert d'axe au pied.",fact,SOLE) for n,fact in ((1,"Il agit sur le troisième orteil."),(2,"Il agit sur le quatrième orteil."),(3,"Il agit sur le petit orteil."))},
# dos et tronc
"muscle_trapezius":("Le haut lève l'épaule, le milieu serre les scapulas et le bas les abaisse.","Il a la forme d'un grand losange avec celui de l'autre côté.",POSTURE),
"muscle_rhomboid_major":("Il ramène la scapula vers la colonne, comme pour ramer.","Il est sous le trapèze.",POSTURE),
"muscle_rhomboid_minor":("Il aide le grand rhomboïde à tenir la scapula.","Il est juste au-dessus de lui.",POSTURE),
"muscle_levator_scapulae":("Il lève la scapula, par exemple quand on hausse les épaules.","Il part des quatre premières vertèbres du cou.",NECK),
"muscle_serratus_anterior":("Il plaque la scapula contre le thorax et l'avance pour donner un coup de poing.","Ses dents se voient sur le côté des côtes.","Si son nerf est touché, la scapula se décolle du dos quand on pousse un mur."),
"muscle_pectoralis_minor":("Il tire la scapula vers l'avant et vers le bas.","Les vaisseaux et les nerfs du bras passent derrière lui.","S'il est raide, l'épaule part vers l'avant. L'étirer doucement aide."),
"muscle_subclavius":("Il tient la clavicule près du sternum.","Il est petit et caché sous la clavicule.","Il protège un peu les vaisseaux quand la clavicule se casse."),
"rectus":("Il rapproche les côtes du bassin. Il se durcit aussi quand on tousse.","Des bandes fibreuses le coupent en carrés : ce sont les tablettes.","Après une grossesse, les deux côtés peuvent rester écartés. La rééducation aide."),
"muscle_external_oblique":("Il tourne le tronc vers le côté opposé.","C'est le plus superficiel. Ses fibres descendent comme des mains dans les poches.",BELLY),
"muscle_internal_oblique":("Il tourne le tronc de son côté, avec l'oblique externe opposé.","Ses fibres croisent celles de l'oblique externe.",BELLY),
"muscle_transversus_abdominis":("Il serre le ventre comme une ceinture et aide à souffler fort.","C'est le plus profond des trois muscles du côté.","Le faire travailler doucement aide à protéger le dos."),
"muscle_linea_alba":("Elle reçoit la traction des muscles des deux côtés et la répartit.","Elle est plus large au-dessus du nombril. Elle contient peu de vaisseaux : les chirurgiens y passent souvent.",BELLY),
"muscle_quadratus_lumborum":("Il penche le tronc de côté et tient la dernière côte quand on inspire.","Il relie le bassin, la colonne et la douzième côte.",BACK),
"muscle_multifidus":("Il bloque finement chaque vertèbre avant même le geste.","Il est surtout épais en bas du dos.","Il maigrit souvent après un mal de dos. Des exercices réguliers le renforcent."),
"muscle_longissimus_thoracis":("Il redresse le dos et freine quand on se penche.","C'est le plus long des muscles qui longent la colonne.",BACK),
"muscle_iliocostalis_lumborum":("Il redresse le dos et le penche de côté.","Il est le plus à l'extérieur des muscles qui longent la colonne.",BACK),
# cou
"muscle_splenius_capitis":("Il tourne la tête de son côté et la tire en arrière.","Son nom vient du mot bandage : il entoure la nuque.",NECK),
"muscle_splenius_cervicis":("Il tourne et redresse le cou.","Il est plus bas et plus fin que le splénius de la tête.",NECK),
"muscle_semispinalis_capitis":("Il empêche la tête de tomber en avant.","C'est un des muscles les plus épais de la nuque.",HEADACHE),
"muscle_sternocleidomastoid":("Il tourne la tête du côté opposé. Les deux ensemble la penchent en avant.","On le voit bien sur le côté du cou quand on tourne la tête.","Chez le bébé, s'il est court, la tête reste penchée. Il faut le montrer tôt."),
"muscle_longus_capitis":("Il penche la tête en avant, comme pour dire oui.","Il est contre la colonne, derrière la gorge.","Des exercices doux de ce muscle aident souvent dans les douleurs du cou."),
"muscle_longus_colli":("Il tient le cou droit, à l'avant.","Il va du haut du cou jusqu'au haut du thorax.","Un choc de voiture par l'arrière peut l'étirer : c'est le coup du lapin."),
"muscle_scalenus_anterior":("Il soulève la première côte quand on inspire fort.","L'artère du bras passe derrière lui, la veine devant. Le nerf phrénique descend dessus.","Un passage trop étroit ici peut endormir le bras, surtout quand on le lève."),
"muscle_scalenus_medius":("Il soulève la première côte et penche le cou.","C'est le plus grand des scalènes. Les nerfs du bras passent devant lui.","Un passage trop étroit ici peut endormir le bras, surtout quand on le lève."),
"muscle_scalenus_posterior":("Il soulève la deuxième côte et penche le cou.","C'est le plus petit et le plus profond des trois.",NECK),
"muscle_platysma":("Il tend la peau du cou et tire les coins de la bouche vers le bas.","Il est très mince et placé juste sous la peau.","Il se relâche avec l'âge et forme des cordes sur le cou. C'est normal."),
"muscle_rectus_capitis_posterior_major":("Il tourne et redresse finement la tête.","Il part de l'axis, la deuxième vertèbre.",HEADACHE),
"muscle_rectus_capitis_posterior_minor":("Il renseigne surtout le cerveau sur la position de la tête.","De petites fibres le relient à l'enveloppe de la moelle.",HEADACHE),
"muscle_obliquus_capitis_superior":("Il redresse la tête et la penche un peu.","Il va de l'atlas à l'os occipital.",HEADACHE),
"muscle_obliquus_capitis_inferior":("Il fait tourner l'atlas, donc la tête, de son côté.","C'est le seul de ce groupe qui ne touche pas le crâne.",HEADACHE),
"muscle_rectus_capitis_anterior":("Il aide à dire oui de la tête.","Il est tout petit, entre l'atlas et la base du crâne.",DEEP),
"muscle_rectus_capitis_lateralis":("Il penche un peu la tête et la stabilise.","Il est à côté de la veine jugulaire interne.",DEEP),
# visage
"muscle_frontalis":("Il lève les sourcils et plisse le front.","Il n'est attaché à aucun os : il tire directement sur la peau.",FACE),
"muscle_occipitalis":("Il tire le cuir chevelu en arrière.","Une large toile fibreuse le relie au frontal.",HEADACHE),
"muscle_temporoparietalis":("Il bouge un peu la peau au-dessus de l'oreille.","Il est très variable et souvent peu visible.","Il est rarement malade."),
"muscle_orbicularis_oculi":("Il ferme l'œil et étale les larmes à chaque clignement.","On cligne environ 15 fois par minute.",FACE+" L'œil resté ouvert doit être protégé."),
"muscle_corrugator_supercilii":("Il rapproche les sourcils, quand on se concentre ou qu'on est inquiet.","Il crée les plis verticaux entre les sourcils.","Des injections de toxine botulique le détendent pendant quelques mois."),
"muscle_procerus":("Il abaisse la peau entre les sourcils.","Il est à la racine du nez et crée un pli horizontal.","Il est rarement malade."),
"muscle_nasalis":("Une partie serre la narine, l'autre l'ouvre.","Il est sur le côté du nez.","Chez un bébé, des narines qui battent à chaque respiration sont un signe de gêne. Il faut appeler le 15 ou le 112."),
"muscle_depressor_septi_nasi":("Il tire la pointe du nez vers le bas, surtout quand on sourit.","Il est petit, juste au-dessus de la lèvre.","Il est rarement malade."),
"muscle_levator_labii_superioris_alaeque_nasi":("Il ouvre la narine et lève la lèvre, dans une expression de dégoût.","C'est un des muscles au nom le plus long.",SMILE),
"muscle_levator_labii_superioris":("Il lève la lèvre et montre les dents du haut.","Il part juste sous l'œil.",SMILE),
"muscle_zygomaticus_major":("Il tire le coin de la bouche en haut et en dehors : c'est le muscle du sourire.","Il part de la pommette.",SMILE),
"muscle_zygomaticus_minor":("Il aide à lever la lèvre du haut.","Il est à côté du grand zygomatique, et manque chez certaines personnes.",SMILE),
"muscle_levator_anguli_oris":("Il lève le coin de la bouche.","Il est caché sous les autres muscles de la joue.",SMILE),
"muscle_risorius":("Il élargit la bouche sur le côté.","Il est fin et manque chez certaines personnes.",SMILE),
"muscle_buccinator":("Il plaque la joue contre les dents et garde les aliments au bon endroit.","Il sert aussi à souffler et à siffler. Le canal de la glande salivaire de la joue le traverse.","Quand il est paralysé, les aliments restent coincés dans la joue."),
"muscle_orbicularis_oris":("Il ferme et avance les lèvres, pour embrasser, siffler ou parler.","Il est formé en partie par les muscles voisins qui se croisent.",SMILE),
"muscle_mentalis":("Il lève la peau du menton et pousse la lèvre du bas, pour bouder ou boire.","Il donne parfois un aspect de peau d'orange au menton.","Il est rarement malade."),
"muscle_depressor_labii_inferioris":("Il abaisse la lèvre du bas et montre les dents.","Il est en partie couvert par l'abaisseur de l'angle.",SMILE),
"muscle_depressor_anguli_oris":("Il tire le coin de la bouche vers le bas, dans la tristesse.","Il a la forme d'un triangle.",SMILE),
# mâchoire
"muscle_masseter":("Il ferme la mâchoire avec une grande force.","On le sent durcir sur la joue quand on serre les dents.",JAW),
"muscle_temporalis":("Il ferme la mâchoire et la tire en arrière.","Il est en éventail sur la tempe. On le sent bouger quand on mâche.",JAW+" Chez une personne de plus de 50 ans, une douleur nouvelle à la tempe doit faire consulter vite."),
"muscle_medial_pterygoid":("Il ferme la mâchoire et la bouge de côté pour broyer.","Il fait face au masséter, de l'autre côté de l'os.",JAW),
"muscle_lateral_pterygoid":("Il tire la mâchoire vers l'avant et aide à ouvrir la bouche.","C'est le seul des quatre grands muscles de la mastication qui aide à ouvrir.","Un craquement de la mâchoire sans douleur est banal. Si elle se bloque, il faut consulter."),
# sous le menton
"muscle_digastric":("Il ouvre la bouche, ou soulève l'os hyoïde quand on avale.","Il a deux ventres réunis par un tendon, avec deux nerfs différents.",SWALLOW),
"muscle_mylohyoid":("Il soulève la langue au début de la déglutition.","Avec celui de l'autre côté, il forme le plancher de la bouche.","Un plancher de la bouche gonflé et dur, avec de la fièvre, est une urgence."),
"muscle_geniohyoid":("Il avance l'os hyoïde et ouvre ainsi le passage.","Il est juste au-dessus du mylo-hyoïdien.",SWALLOW),
"muscle_stylohyoid":("Il tire l'os hyoïde vers le haut et l'arrière.","Le tendon du digastrique le traverse souvent.",SWALLOW),
"muscle_sternohyoid":("Il redescend l'os hyoïde après chaque déglutition.","Il est à l'avant du cou, tout près de la ligne du milieu.",DEEP),
"muscle_omohyoid":("Il abaisse l'os hyoïde.","Il a deux ventres et va jusqu'à la scapula.",DEEP),
"muscle_sternothyroid":("Il redescend le larynx, par exemple pour chanter grave.","Il est contre la thyroïde.",DEEP),
"muscle_thyrohyoid":("Il rapproche le larynx de l'os hyoïde quand on avale.","Il prolonge le sterno-thyroïdien vers le haut.",SWALLOW),
# respiration
"muscle_diaphragm":("Il descend de 1 à 2 cm au repos, et bien plus quand on respire fort. Il travaille toute la vie, même pendant le sommeil.","Le nerf phrénique, qui vient du cou, le commande.","Le hoquet est une contraction soudaine du diaphragme. S'il dure plus de deux jours, il faut consulter."),
"muscle_external_intercostal":("Ils soulèvent les côtes quand on inspire.","Leurs fibres descendent vers l'avant.",BREATH),
"muscle_internal_intercostal":("Leur plus grande partie abaisse les côtes quand on souffle fort.","Leurs fibres croisent celles des intercostaux externes.","Une forte toux peut les rendre douloureux plusieurs jours."),
"muscle_innermost_intercostal":("Ils aident les intercostaux internes à souffler.","Le nerf et les vaisseaux de chaque côte passent entre eux et les internes.","Une forte toux peut les rendre douloureux plusieurs jours."),
"muscle_transversus_thoracis":("Il abaisse les cartilages des côtes quand on souffle fort.","Il est derrière le sternum. Une artère utile pour les pontages passe devant lui.",DEEP),
"muscle_levatores_costarum":("Ils soulèvent un peu l'arrière des côtes.","Il y en a douze de chaque côté, près de la colonne.",DEEP),
# plancher du bassin
"muscle_pubococcygeus":("Il soutient la vessie et ferme les passages quand on tousse.","Il va du pubis au coccyx.",PELVIC),
"muscle_puborectalis":("Il tire le rectum vers l'avant et fait un coude, qui retient les selles. Il se relâche aux toilettes.","Il forme une boucle derrière le rectum.",PELVIC+" Un petit tabouret sous les pieds aide à aller à la selle."),
"muscle_iliococcygeus":("Il soulève le plancher du bassin.","C'est la partie la plus large et la plus mince de l'élévateur de l'anus.",PELVIC),
"muscle_coccygeus":("Il ferme l'arrière du plancher du bassin.","Il est contre un ligament du sacrum.",PELVIC),
"muscle_tendinous_arch":("Il sert d'attache à l'élévateur de l'anus, comme une corde tendue.","C'est un épaississement du tissu qui couvre l'obturateur interne.",PELVIC),
"muscle_external_anal_sphincter":("Il ferme l'anus. On peut le serrer quand on veut, mais il reste aussi un peu contracté tout seul.","Il entoure un second anneau, le sphincter interne, qui agit sans qu'on y pense.",PELVIC),
}
