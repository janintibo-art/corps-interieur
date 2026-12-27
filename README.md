# Corps Intérieur — V37
Encyclopédie interactive du corps humain, en français, 3D, pour écran et VR. Nom provisoire.

## État de cette livraison

**Projet source Godot, pas les binaires installables.** V37 est une étape vers un atlas pédagogique complet. Le catalogue contient 972 fiches introductives, dont les 206 os usuels du squelette adulte. Parmi ces fiches, 906 comportent un paragraphe anatomique supplémentaire. Le nombre d'os peut varier selon individus et conventions anatomiques.

Le modèle masculin intègre **744 maillages standard indépendants dérivés de BodyParts3D 3.0** (adulte masculin), totalisant 2 213 998 triangles exportés. Les 200 os sourcés sur les 206 os usuels comprennent les 106 os des mains et des pieds, ainsi que les deux scapulas. Les 544 maillages non osseux incluent la peau, 23 disques intervertébraux, 16 cartilages costaux, 8 ligaments et membranes, 330 muscles ou groupes musculaires, 28 dents permanentes, les pièces de l'encéphale, la paroi cardiaque et les organes, vaisseaux et structures nerveuses des versions antérieures. Les quatre cavités du cœur et le septum sont découpés dans la paroi du cœur de la source (FMA7274) ; les quatre valves sont reconstituées par l'application ; l'intérieur des yeux et des reins et les pièces du larynx viennent des atlas HuBMAP. L'encéphale est assemblé à partir des pièces disponibles ; quelques parties du cortex manquent dans la source. La moelle épinière vient des atlas HuBMAP, sans les racines ni les nerfs. Il manque encore les six osselets auditifs. Les systèmes musculaire et organiques restent incomplets ; le modèle féminin compte 949 maillages, dont 136 issus d'un atlas féminin réel, 809 adaptés du modèle masculin et 4 valves reconstituées. Les limites et licences sont documentées et les formes schématiques sont identifiées. Ce logiciel n'est ni validé médicalement ni destiné au diagnostic.

## Super HD sur PC
La version Windows (écran) ajoute un niveau de qualité « Super HD » : 744 maillages masculins et 735 féminins denses, éclairage de studio et matières par tissu. Téléphone, Quest et Windows VR ne changent pas. Voir `docs/SUPER_HD.md`.

## Nouveautés V37 — Toutes les fiches sont complètes
- Les 677 fiches restantes ont leurs trois rubriques : peau, cœur et vaisseaux, organes entiers, glandes, os, disques, ligaments, dents et tous les muscles. Les 972 fiches du catalogue sont maintenant complétées.
- Les structures semblables, comme les phalanges ou les côtes, partagent une partie de leurs textes.
- Textes originaux dans `scripts/fuller_catalog_v37.py` et `scripts/fuller_muscles_v37.py`, sources dans `docs/SOURCES.md`. Information générale, non validée médicalement.

## Nouveautés V36 — Les valves du cœur s'ouvrent et se ferment
- Avec Animer, les quatre valves suivent le battement, chez l'homme et chez la femme : mitrale et tricuspide s'ouvrent quand les ventricules se remplissent, aortique et pulmonaire quand ils se contractent. Sans animation, elles sont fermées.
- Nouveau rythme Au ralenti (12 battements par minute), sur l'écran et en VR. À voir dans la région Cœur · valves et septum, ou dans Cœur · détails avec une coupe.
- **Ces valves sont reconstituées.** Dans BodyParts3D, il manquait un feuillet à la mitrale et un à la tricuspide ; dans les atlas HuBMAP, les valves sont figées à moitié ouvertes. Sont mesurés : le contour des passages, la place des valves de sortie, les pointes des muscles papillaires. Sont dessinés par l'application : la forme des feuillets, leur épaisseur et les cordages (`scripts/build_valves.py`).
- Pas de version Super HD des valves : elles gardent leur maillage standard dans ce mode.

## Nouveautés V35 — Fiches du cerveau, de la moelle et des organes génitaux
- 133 fiches complétées de plus : utérus, ovaires, trompes, vagin, seins et ligaments, testicules et prostate, cerveau, nerfs optiques et 30 segments de la moelle. Total : 295.
- Mêmes rubriques que la V34 : Comment ça marche, Repères et À savoir pour la santé. Textes dans `scripts/fuller_catalog_v35.py`.

## Nouveautés V34 — Des fiches plus complètes
- 162 fiches complétées, pour les organes ajoutés depuis la V22 : cœur, œil et ses muscles, rein, larynx, poumons, foie et bile, pancréas, intestins, thymus, amygdales, ganglion et organes génitaux masculins.
- Trois nouvelles rubriques : Comment ça marche, Repères (tailles, quantités, voisinage) et À savoir pour la santé. En VR, chaque rubrique est une page du panneau.
- En VR, le texte ne passe plus sous les boutons de zoom, et les longs textes continuent sur la page suivante.
- Les textes sont originaux (`scripts/fuller_catalog_v34.py`) et leurs sources sont dans `docs/SOURCES.md`. Ils restent une information générale, non validée médicalement.

## Nouveautés V33 — Le cœur bat, les poumons respirent
- Bouton Animer, sur l'écran et en VR : le cœur bat, les poumons se remplissent, le diaphragme descend et les côtes s'écartent, chez l'homme et chez la femme.
- Deux rythmes : au repos (70 battements et 14 respirations par minute) et à l'effort (140 et 30).
- Nouvelle région Cœur et respiration. L'animation fonctionne aussi dans les autres régions, avec les couches et avec la coupe.
- Les maillages ne changent pas : la carte graphique déplace leurs sommets (`shaders/living.gdshaderinc`, `scripts/living.gd`), d'après des repères mesurés sur chaque corps (`scripts/build_motion.py`). Sur téléphone, le mouvement est calculé 30 fois par seconde et tout s'arrête quand l'animation est coupée.
- C'est un mouvement simplifié et un peu amplifié, à but pédagogique. Les valves s'ouvrent et se ferment depuis la V36.

## Nouveautés V32 — Thymus, amygdales et ganglion
- Les deux lobes du thymus, les deux amygdales palatines et un ganglion lymphatique ouvert en 4 pièces, chez l'homme et chez la femme.
- Trois nouvelles régions : Thymus · lobes, Amygdales · gorge, et Ganglion lymphatique · intérieur.
- Les lobes viennent de BodyParts3D, les autres pièces des atlas HuBMAP (CC BY 4.0) : `scripts/build_lymphatic.py`. Les amygdales sont réduites pour tenir dans la gorge du modèle. La place du ganglion dans l'abdomen est un choix de l'application.
- La langue et la paroi de la gorge manquent dans les sources. Pas de version Super HD pour ces pièces.

## Nouveautés V31 — Muscles de l'œil
- Les six muscles qui font bouger chaque œil : quatre muscles droits et deux muscles obliques, chez l'homme et chez la femme.
- Nouvelle région Yeux · muscles, avec l'œil, les nerfs optiques et leur croisement. Choisir un muscle dans la recherche ouvre cette région.
- Ces 24 maillages viennent des atlas HuBMAP masculin et féminin (CC BY 4.0), ajustés au globe et au nerf optique par `scripts/build_eye_muscles.py`. Les globes de l'application sont plus grands que nature : les muscles sont donc plus courts derrière l'œil que dans la réalité.
- Le releveur de la paupière et la trochlée manquent dans les sources. Pas de version Super HD pour ces pièces.

## Nouveautés V30 — Pancréas et intestins
- Les 4 parties du pancréas, les 4 parties du duodénum, le jéjunum, l'iléon et les 7 parties du côlon, du cæcum au sigmoïde, chez l'homme et chez la femme.
- Deux nouvelles régions : Pancréas et duodénum · parties, et Intestins · parties.
- Toutes ces pièces divisent les organes de BodyParts3D, à des repères anatomiques ; l'emplacement exact des limites est approché : `scripts/build_digestive.py`.
- Le côlon sigmoïde est court dans la source. Pas de version Super HD pour ces pièces.

## Nouveautés V29 — Foie et voies biliaires
- Les 8 segments du foie, les 5 conduits de la bile, les 2 conduits du pancréas, la veine porte et les 3 veines hépatiques, chez l'homme et chez la femme.
- Deux nouvelles régions : Foie · segments et Foie · voies biliaires et veines.
- Les segments divisent le foie de BodyParts3D d'après le dessin des atlas HuBMAP ; leurs limites internes sont calculées. Les conduits et les veines viennent des atlas HuBMAP (CC BY 4.0), placés d'après le foie, la vésicule biliaire et le pancréas : `scripts/build_liver.py`.
- Les artères du foie ne sont pas encore représentées. Pas de version Super HD pour ces pièces.

## Nouveautés V28 — Poumons
- Les 5 lobes, les 20 segments (10 par poumon) et les bronches de chaque lobe sont maintenant des pièces séparées, chez l'homme et chez la femme.
- Quatre nouvelles régions : Poumons · lobes, Bronches · par lobe, Poumon droit · segments, Poumon gauche · segments. Avec une coupe, les bronches apparaissent dans les segments.
- Les lobes sont des pièces réelles de BodyParts3D. Les segments les divisent d'après le dessin des atlas HuBMAP, masculin et féminin ; leurs limites internes sont calculées : `scripts/build_lungs.py`.
- Pas de version Super HD pour ces pièces.

## Nouveautés V27 — Larynx
- Six cartilages : cricoïde, épiglotte, aryténoïdes et corniculés, chez l'homme et chez la femme.
- Onze muscles du larynx, dont le muscle vocal, dans l'épaisseur des cordes vocales. L'atlas féminin ne les contient pas : ceux de l'homme sont ajustés au larynx féminin et signalés comme adaptés.
- Nouvelle région Larynx · cartilages et muscles, avec le cartilage thyroïde et l'os hyoïde comme repères.
- Ces 34 maillages viennent des atlas HuBMAP (CC BY 4.0), placés par `scripts/build_larynx.py`. La muqueuse et les ligaments du larynx ne sont pas représentés. Pas de version Super HD.

## Nouveautés V26 — Intérieur du rein
- Six pièces par rein, chez l'homme et chez la femme : cortex, colonnes, pyramides avec leurs papilles, petits calices, grands calices et bassinet.
- Nouvelles régions Rein droit · intérieur et Rein gauche · intérieur, à explorer avec la coupe frontale.
- Ces 24 maillages viennent des atlas HuBMAP masculin et féminin (CC BY 4.0), ajustés à la forme des reins de l'application par `scripts/build_kidneys.py`.
- L'uretère de BodyParts3D a déjà un bassinet et des calices, moins détaillés : il est masqué quand un calice ou le bassinet de l'atlas est sélectionné. Pas de version Super HD pour ces pièces.

## Nouveautés V25 — Intérieur de l'œil
- Onze pièces par œil, chez l'homme et chez la femme : sclère, cornée, iris, cristallin, corps ciliaire, ligament suspenseur du cristallin, choroïde, rétine, macula, papille optique et corps vitré.
- Nouvelles régions Œil droit · intérieur et Œil gauche · intérieur, à explorer avec la coupe sagittale. La cornée et le corps vitré y sont transparents.
- Ces 44 maillages viennent des atlas HuBMAP masculin et féminin (CC BY 4.0), placés dans les globes de l'application par `scripts/build_eyes.py`. Ces globes sont plus grands que nature, les pièces ont donc été agrandies.
- Les muscles qui font bouger l'œil sont ajoutés en V31. Pas de version Super HD pour ces pièces.

## Nouveautés V24 — Intérieur du cœur
- Les deux atriums, les deux ventricules et la valve aortique ne sont plus schématiques, chez l'homme et chez la femme. Le septum interventriculaire est ajouté.
- Les cavités sont découpées dans la vraie paroi du cœur de l'application : elles correspondent aux valves, aux muscles papillaires, aux coronaires et aux vaisseaux déjà présents. La limite entre deux pièces est approchée.
- La valve aortique vient des atlas HuBMAP : celle d'un homme pour l'homme, celle d'une femme pour la femme.
- Région Cœur · détails pour l'ensemble, à explorer avec la coupe frontale ; nouvelle région Cœur · valves et septum pour l'intérieur seul.
- Pas de version Super HD pour ces pièces.

## Nouveautés V23 — Conduits déférents et zones de la prostate
- Conduits déférents droit et gauche : le trajet complet, de l'épididyme à la vésicule séminale, est visible dans la région Bassin · organes.
- Nouvelle région Prostate · zones et conduits : zones périphérique, centrale et de transition, canaux éjaculateurs, urètre et vésicules séminales.
- Ces 7 maillages viennent de l'atlas HuBMAP masculin (CC BY 4.0), ajustés aux organes de l'application : `scripts/build_ducts.py`. Le conduit déférent, trop fin dans l'atlas, a été épaissi à 2,4 mm. Pas de version Super HD.

## Nouveautés V22 — Urètre, épididymes et vésicules séminales
- Cinq nouveaux maillages chez l'homme, dans la région Bassin · organes : urètre, épididymes droit et gauche, vésicules séminales droite et gauche. Ils viennent de BodyParts3D et gardent leur position d'origine.
- L'urètre féminin n'est pas représenté : aucune des sources utilisées ne le contient. Sa fiche le dit.
- Ces pièces sont peu détaillées dans la source, même en Super HD.

## Nouveautés V21 — Moelle épinière
- La moelle épinière schématique est remplacée par un vrai maillage, chez l'homme et chez la femme. Elle part de la moelle allongée, suit le canal des vertèbres et s'arrête en face de L2 chez l'homme et de L1 chez la femme.
- Région Moelle épinière · segments : 30 segments chez l'homme (C1 à S5), 29 chez la femme, dont l'atlas n'a pas S5. Chaque fiche donne la vertèbre en face, le rôle principal et une zone de peau repère.
- Ces 61 maillages viennent des atlas HuBMAP (CC BY 4.0) : `scripts/build_spinal_cord.py`. Les trous de la source sont rebouchés. Les racines, les nerfs spinaux et les méninges ne sont pas représentés.
- Pas de version Super HD pour ces pièces.

## Nouveautés V20 — Genou et ligaments de l'utérus
- Genou, chez l'homme et la femme : ligaments croisés, collatéraux, antérolatéral et patellaire, ménisques médial et latéral. Régions Genou droit et Genou gauche, cadrées sur l'articulation.
- Femme : ligaments ronds, utéro-sacrés, cardinaux, suspenseurs et propres de l'ovaire, ligament large. Ce dernier enveloppe l'utérus ; il n'apparaît que lorsqu'on le choisit.
- Ces 43 maillages viennent des atlas HuBMAP (Visible Human Male et Female, CC BY 4.0), y compris pour l'homme. Ils sont recalés sur les os de l'application : `scripts/build_ligaments.py`.
- Recherche : les structures dont le nom correspond passent avant celles qui le mentionnent seulement.
- Pas de version Super HD pour ces pièces, dont la source est peu dense.

## Nouveautés V19 — Plancher pelvien et ligaments
- Plancher pelvien : pubo-coccygien, pubo-rectal, ilio-coccygien, coccygien et arc tendineux de chaque côté, sphincter externe de l'anus.
- Ligaments inguinaux, longs ligaments plantaires, membranes interosseuses des avant-bras et des jambes, ligne blanche.
- Deux régions : Bassin · os et ligaments, et Muscles · plancher pelvien, qui garde les os du bassin visibles pour situer les muscles.
- Le coccyx a maintenant un vrai maillage : la source le livrait soudé au sacrum. Les deux sont séparés à l'endroit le plus étroit et remplacent la forme schématique, qui était mal placée.
- Les 20 nouvelles pièces et le coccyx existent chez l'homme et la femme, en standard et en Super HD. Celles de la femme sont adaptées du modèle masculin ; chaque fiche du plancher pelvien explique la différence.

## Nouveautés V18 — Colonne et cage thoracique
- 23 disques intervertébraux, de C2-C3 à L5-S1, chacun avec sa fiche et ses deux vertèbres liées.
- Cartilages costaux 1 à 7 de chaque côté ; les cartilages 8 à 10 forment une seule pièce par côté, comme dans la source.
- 11 muscles de la respiration : diaphragme, intercostaux externes, internes et intimes, transverse du thorax, élévateurs des côtes. Les intercostaux forment une pièce par côté et par plan, pas une par espace.
- Trois régions : Colonne vertébrale, Cage thoracique et Muscles · respiration.
- Les 50 pièces existent pour l'homme, en Super HD sur PC, et pour la femme, où elles sont adaptées du modèle masculin.

## Nouveautés V17 — Corps féminin
- Le mannequin féminin schématique est remplacé par 676 maillages, avec les mêmes régions détaillées que l'homme.
- Dix maillages viennent d'un atlas féminin réel (HuBMAP, d'après le Visible Human Female) : peau, glandes mammaires, vessie, utérus, trompes, ovaires et vagin.
- Les 666 autres (os, muscles, dents, encéphale, vaisseaux, organes communs) sont les maillages masculins portés à des proportions féminines moyennes, tirées de mesures publiées, grâce au projet human-muscle-rig.
- Chaque fiche dit si la pièce est féminine réelle ou adaptée. Le bouton Source 3D ouvre la bonne source.
- La peau est ajustée au corps adapté : silhouette affinée ; mains, avant-bras et pieds repris de la peau adaptée. Une pièce adaptée montre des proportions moyennes, pas l'anatomie d'une femme réelle.
- Cinq fiches de plus : glandes mammaires, trompes utérines et vagin.
- Reconstruction : `scripts/build_female.py` puis `scripts/build_female_native.py`.

## Nouveautés V16 — Encéphale
- L'encéphale schématique est remplacé, sur le modèle masculin, par un assemblage de vrais maillages.
- Encéphale · surface : 26 gyrus, lobes occipitaux, cervelet, substance blanche et tronc cérébral, avec une teinte de repérage par lobe.
- Encéphale · profondeur : insula, noyaux gris, capsule interne, corps calleux, fornix, plexus choroïdes, thalamus, hippocampe et ventricules.
- Voie visuelle complète à suivre de fiche en fiche : yeux, nerfs optiques, chiasma, tractus, corps géniculés, lobes occipitaux.
- Quand une pièce de l'encéphale est choisie, l'enveloppe assemblée s'efface pour ne pas la cacher.
- 64 maillages et 63 fiches de plus. La source nomme « accessory short gyrus » la pièce qui occupe la place du gyrus frontal inférieur ; la fiche le signale.

## Nouveautés V15 — Téléphone, démarrage rapide, dents et nuque
- Interface téléphone dédiée : la vue 3D occupe l'écran, un seul volet s'ouvre à la fois (Systèmes, Catalogue ou Fiche), les textes et boutons suivent la densité de l'écran et les listes défilent sous le doigt. Les tablettes et le PC gardent les trois colonnes. Aperçu sur PC : `godot --path . -- --telephone`.
- Le bouton Retour d'Android annule la dernière étape au lieu de fermer l'application. L'écran n'est redessiné que lorsque quelque chose change, pour ménager la batterie.
- Démarrage : les formes de collision ne sont plus construites pour toutes les pièces au lancement, mais à la première sélection qui les concerne. Mesures dans `docs/TESTS_V15.md`.
- Recherche : les mots peuvent être tapés dans n'importe quel ordre et l'apostrophe du clavier est acceptée. Le côté droit ou gauche se lit au début des noms longs (D ou G).
- 48 maillages masculins : 28 dents permanentes (sans les dents de sagesse, absentes de la source) avec leur région Dents, 12 muscles profonds entre le crâne et les premières vertèbres, 8 muscles du visage.

## Nouveautés V14 — Visage, cou et anatomie haute définition
- 61 nouveaux maillages standard du modèle masculin (69 STL contrôlés) : expression du visage (29), mastication (8), muscles du cou (24). L'orbiculaire de la bouche est une structure unique ; les muscles droit et gauche sont distincts quand la source les distingue.
- Trois régions supplémentaires : tête musculaire entière (37 entrées), expression du visage et mastication. La région du cou compte maintenant 38 entrées, la région générale du tronc 70 (incluant le cou).
- Première bibliothèque de 22 variantes HD, retransformées à partir des mêmes STL originaux et non par subdivision des modèles réduits : peau, paroi cardiaque, scapulas, une sélection de muscles du dos, du cou, des jambes et des pieds, masséters, temporaux et orbiculaires des yeux. Le total de triangles de ces 22 variantes est 529 608, contre 152593 pour leurs équivalents standard.
- Ultra Windows / PCVR active uniquement les variantes visibles et disponibles. Les variantes masquées sont retirées de la scène, le maillage standard reste disponible. Sélection, collision, plans de coupe et cadrage utilisent la géométrie active. Les structures sans variante HD conservent leur maillage standard.
- Les APK Android et Quest excluent complètement les 22 géométries HD, et conservent les 559 maillages standard. Les quatre archives de ressources Godot ont été testées localement ; les binaires installables et le matériel restent à tester.
- Le guide `docs/QUALITE_V14.md` explique comment comparer les profils. HD ne signifie pas précision médicale ni exhaustivité.

## Nouveautés V13 — Zoom, qualité graphique et muscles axiaux
- 40 nouveaux maillages du modèle masculin (48 STL contrôlés). Quatre régions : dos (14 entrées), thorax musculaire (8), abdomen (10), cou (14). Les six groupes du tronc V10 sont conservés. Les 458 maillages V12 restent inchangés.
- Écran : zoom continu par curseur, boutons et molette ; 100 % revient à la distance de cadrage ; déplacement latéral avec clic droit/milieu glissé. Sur téléphone, pincement à deux doigts et déplacement à deux doigts ; un doigt tourne ou sélectionne.
- PC : profils Éco, Équilibrée, Haute, Ultra. Ils modifient la résolution du viewport en Éco, l'anticrénelage MSAA, les ombres, l'éclairage ; les maillages sont identiques. Les préférences sont sauvegardées séparément.
- Téléphone : sélection automatique entre Éco et Équilibrée selon des échantillons de FPS, cible de 60 images/s ; aucune ombre dynamique. Les seuils restent à calibrer sur appareils.
- VR : zoom progressif, retour au cadrage, rotation autour du point étudié. Le joueur et sa caméra ne sont pas déplacés. Profil graphique indépendant PCVR / Quest ; Quest limité à 4× MSAA et sans ombres dynamiques. FPS indicatifs à l'écran et en VR. Les affichages réels et la fluidité doivent être contrôlés sur matériel.
- Consulter `docs/QUALITE_V13.md` pour la procédure de test comparative. En V13, les réglages graphiques modifiaient seulement le rendu. V14 introduit les premières variantes HD.

## Nouveautés V12 — Bassin, jambes et pieds
- 92 nouveaux muscles ou groupes musculaires sur le modèle masculin : 22 pour le bassin et les hanches, 12 pour les cuisses, 24 pour les jambes, 34 pour les pieds. Avec les huit groupes déjà présents, la région générale des membres inférieurs contient 100 entrées musculaires.
- Sept régions détaillées écran et VR : bassin / hanches, cuisse droite et gauche, jambe droite et gauche, pied droit et gauche. Les quatre lombricaux et les trois interosseux plantaires de chaque pied sont sélectionnables individuellement ; les interosseux dorsaux restent un groupe. Les grands groupes V10 sont conservés sans subdivision artificielle.
- Fiches françaises, recherche par nom ou identifiant FMA, liens anatomiques, coupe, isolement, cadrage et quiz écran. Les 96 STL vérifiés sont documentés dans le journal V12, et les 366 GLB précédents sont conservés.
- Aucune géométrie féminine de secours pour les nouveaux muscles. Le système reste incomplet notamment au niveau du tronc, du cou et du visage. L'aperçu des maillages se trouve dans la documentation (rendu Blender, pas une capture de l'application).

## Nouveautés V11 — Muscles détaillés du membre supérieur
- 74 nouveaux maillages anatomiques sourcés et autant de fiches : 16 structures des épaules et des bras (dont les quatre muscles de la coiffe des rotateurs de chaque côté), 38 des avant-bras (19 par côté) et 20 muscles ou groupes intrinsèques des mains (10 par côté). Les muscles du pouce, du petit doigt, les lombricaux et les interosseux deviennent accessibles.
- Six régions supplémentaires, en écran et en VR : épaules, bras / coudes, avant-bras droit et gauche, main droite et gauche. La région générale des membres supérieurs contient maintenant 80 structures musculaires. Les régions du tronc et des membres inférieurs restent en place.
- Fiches avec fonction, localisation, relations et liens vers les repères osseux ; recherche par nom, synonymes ou FMA ; sélection directe, zoom, coupes V9, favoris et quiz V8.
- 86 STL sources contrôlés par taille, Git SHA et SHA-256. Les GLB dérivés conservent le même repère anatomique ; les 292 maillages V10 ne sont pas modifiés. Les muscles dont la source contient plusieurs chefs sont groupés. Les ensembles de lombricaux et d'interosseux demeurent des groupes, pas des éléments individuels.
- Les nouveaux muscles sont anatomiquement présents chez les deux sexes, mais il n'existe ici qu'un jeu de maillages masculins. Le logiciel n'invente pas de géométrie féminine de secours pour ces nouvelles fiches : elles sont accessibles sur le modèle masculin, les régions détaillées indisponibles sont désactivées en mode féminin.
- À la V11, le système musculaire restait incomplet, notamment les pieds, le visage, le cou et les muscles profonds. L'aperçu des maillages V11 est dans la documentation (rendu de contrôle Blender, pas une capture du logiciel).

## Nouveautés V10 — Maillages et étude musculaire
- Surface cutanée masculine réelle issue du modèle BodyParts3D 3.0 ; le modèle féminin demeure schématique. La surface source comprend des surfaces internes et n'est pas un volume étanche.
- Les vingt fiches musculaires existantes sont désormais associées à des maillages sourcés : deltoïdes, biceps, triceps, grands pectoraux, droits de l'abdomen, quadriceps, ischio-jambiers, gastrocnémiens, grands dorsaux et grands glutéaux, des deux côtés. Les groupes composites réunissent les pièces sources listées dans le manifeste ; leurs composants ne sont pas manipulables séparément.
- Nouveaux maillages de la scapula gauche et de la paroi cardiaque. Les organes et os précédemment importés sont conservés sans changement.
- Trois régions accessibles à l'écran et en VR : Muscles · membres supérieurs, Muscles · tronc et Muscles · membres inférieurs. Des liens pédagogiques relient les muscles aux os et aux muscles associés. Quiz V8 et coupes V9 fonctionnent avec les nouvelles géométries.
- Les 51 fichiers STL utilisés ont été identifiés dans l'arbre Git épinglé, validés par taille et SHA Git, et conservés dans le journal de provenance via leur SHA-256. Les GLB produits possèdent leur propre SHA-256 et un comptage des triangles réellement exportés. Les STL d'origine ne font pas partie de cette archive.
- Un aperçu séparé dans la documentation montre des rendus de ces maillages (pas une capture de l'application).

## Nouveautés V9 — Plans de coupe interactifs (écran et VR)
- Trois plans orthogonaux solidaires du modèle : sagittal (gauche/droite), frontal (avant/arrière), transversal (haut/bas).
- Sur écran : choisissez le plan au-dessus de la vue 3D, déplacez son curseur de 0 à 100 % et utilisez Inverser pour conserver l'autre côté. L'intervalle s'adapte aux structures visibles, à la région et à une éventuelle isolation.
- Sur casque VR : cinq commandes spatiales à gauche du panneau existant : Coupe / axe (cycle Sans coupe → Sagittale → Frontale → Transversale), Plan − / Plan + (déplacement par 10 %), Inverser et Sans coupe. Le plan reste attaché à l'anatomie lors de la rotation et du zoom.
- La sélection des modèles par rayon est limitée au demi-espace conservé. 
- Les matériaux, les couleurs des systèmes et le statut des maillages sont conservés. Désactiver la coupe restaure la vue d'origine. Le quiz V8 suspend temporairement la coupe et la restaure au retour.
- **Ce sont des coupes visuelles de maillages** : elles ne génèrent pas une surface anatomique ou histologique au niveau du plan, ne correspondent pas à un scanner médical et ne dévoilent que les structures réellement présentes dans la scène. Pas de nouveau maillage en V9. Les réglages de coupe ne sont pas sauvegardés entre deux sessions.

## Nouveautés V8 — Apprentissage (Windows et Android)
- Ajouter ou retirer des favoris avec les boutons ☆ / ★ de la fiche sélectionnée. Ils sont mémorisés hors connexion dans le fichier de préférences utilisateur `user://study_v8.cfg`, et le filtre Favoris seuls ne montre que les fiches enregistrées et compatibles avec les autres filtres.
- Bouton Quiz 3D : jusqu'à dix structures différentes issues des maillages sourcés de la région et du système choisis ; quatre propositions par question. Au moins quatre maillages sont nécessaires. Le texte de recherche et les favoris ne restreignent pas le quiz. L'identification se fait sur un modèle isolé, orientable et zoomable. Une seule réponse par question, correction avec la localisation et score final.
- Retour à l'atlas : restauration de la sélection, de la caméra, des systèmes, des masquages et de la région. Les préférences sont locales à l'installation, pas synchronisées entre appareils.
- Pas de quiz/favoris VR pour l'instant, pas de nouveau maillage. Le mannequin féminin reste schématique et ne participe pas au quiz basé sur les maillages sources.

## Fonctionnalités écran
- Homme / Femme, rotation libre, vues face/dos/profil, zoom, peau/muscles/organes/squelette.
- Activation indépendante de 11 systèmes, sélection de structures via clic/toucher ou catalogue. Raccourcis régionaux : tête, thorax et rachis, chaque main et chaque pied, organes de la tête et du cou, thorax, abdomen et bassin. Cadrage sur la région et filtrage du catalogue correspondant.
- Trois régions détaillées (« Cœur · détails », « Encéphale · surface » et « Encéphale · profondeur ») donnent accès aux sous-structures et aux repères voisins en masquant les enveloppes générales. Les sous-structures V7 restent masquées dans la vue d'ensemble sauf si sélectionnées ; elles restent accessibles depuis le catalogue. Le filtre source retire les formes schématiques.
- 597 fiches proposent des liens entre structures associées ; choisir un lien ouvre et isole la structure, même si elle appartient à un autre système. Veines en bleu et artères en rouge (repères pédagogiques, non indication d’oxygénation).
- Recherche par nom, région ou identifiant FMA (accents facultatifs), filtre par système et filtre « Maillages anatomiques seuls ».
- Fiche liée au modèle : localisation, fonction, structure, détail le cas échéant, lien bibliographique.
- Surbrillance, isolement, masquage individuel réversible, restauration, cadrage sur les limites du maillage importé.
- Interface paysage, souris/toucher simulé, catalogue entièrement hors connexion. Ouvrir un lien bibliographique nécessite Internet.

## VR expérimentale
- Projet partagé ; scène OpenXR distincte, origine/caméra/sticks.
- Mannequin 3D en face du visiteur, pièces sélectionnables via rayon et gâchette.
- Panneaux spatiaux : couches, organes, squelette, sexe, isolation, masquage, rotation, zoom, restauration et filtre des maillages anatomiques.
- Précédent/suivant dans le système ou la région active, pagination des fiches longues. Les pages de liens anatomiques sont consultables avec « Fiche + » ou « Lien anatomique » ; ce dernier ouvre le lien affiché. Bouton « Région suivante » pour agrandir les régions à étudier, puis zoom individuel et retour à la région.
- Aucun déplacement artificiel obligatoire. Hand tracking, passthrough et saisie par clavier VR restent à développer.
- Test matériel requis : Quest 3 autonome et PCVR via Link/Air Link ou autre runtime OpenXR compatible. Si le runtime n'est pas disponible, la version PC VR revient en mode écran avec un message.

## Lancer localement
1. Godot 4.4.1 Standard (GDScript, pas .NET) recommandé pour les compilations CI. Les tests locaux ont été effectués avec Godot 4.8.
2. Ouvrir le fichier project.godot dans Godot, laisser l'import terminer, puis F6/F5 (F5 pour la scène principale).
3. Pour lancer le mode PC VR : lancer la version VR exportée, ou depuis terminal `godot --path . -- --vr` avec un runtime OpenXR actif. En mode Vulkan, l'initialisation XR doit être activée avant le démarrage ; ce projet utilise Compatibility.
4. Consulter docs/BUILD.md pour les quatre exports, docs/ROADMAP.md pour le chantier anatomique.

## Vérifier
```bash
godot --headless --editor --import --quit
godot --headless --script res://tests/smoke.gd
godot --headless --script res://tests/ui_phone_v15.gd
```
Résultats attendus : TESTS_OK et PHONE_OK. Ce test n'établit pas le fonctionnement sur le matériel Android/XR.

## Arborescence
- data/catalog.json : catalogue en français et géométries de test.
- scripts/generate_catalog.py : générateur reproductible du catalogue.
- scripts/atlas_model.gd : modèles, couches, sélection, intégration glTF.
- scripts/flat.gd : interface écran.
- scripts/vr.gd : expérience immersive.
- export_presets.cfg / .github/workflows/build.yml : export Windows, Android, Windows VR et Meta Quest.
- models/male/ : 744 maillages GLB standard sous licence CC BY-SA 2.1 JP. 134 autres viennent de HuBMAP sous CC BY 4.0. Les 5 pièces du cœur découpées par `scripts/build_heart.py`, les 32 pièces des poumons découpées par `scripts/build_lungs.py`, les 8 segments du foie découpés par `scripts/build_liver.py`, et les 17 pièces du pancréas et des intestins découpées par `scripts/build_digestive.py`, et les 2 lobes du thymus (`scripts/build_lymphatic.py`), restent sous CC BY-SA 2.1 JP.
- models/hd/ : 22 variantes HD issues des mêmes STL, avec plan et manifeste HD dans data/ ; contrôle par scripts/validate_hd_assets.py.
- data/bodyparts3d_manifest.json et data/bodyparts3d_v10_sources.json / data/bodyparts3d_v11_sources.json / data/bodyparts3d_v12_sources.json / data/bodyparts3d_v13_sources.json / data/bodyparts3d_v14_sources.json : identifiants FMA, provenance, empreintes et limites.
- scripts/validate_v10_assets.py, scripts/validate_v11_assets.py, scripts/validate_v12_assets.py, scripts/validate_v13_assets.py et scripts/validate_v14_assets.py : contrôle du contenu des GLB V10 à V14 et de leur SHA-256.
- scripts/import_bodyparts3d.py : conversion reproductible des STL sources.
- docs/ : guide, feuille de route, sources et tests V14.

## Avertissement de qualité
Il reste à compléter les maillages, trouver des os et des muscles féminins réels et valider les descriptions auprès d'une personne qualifiée en anatomie. Les tests V14 sont logiques et incluent l'import des maillages et la sélection 3D. Aucune validation médicale ni essai sur appareil Android ou casque n'a été réalisé. Cette archive est une mise à jour des sources, sans APK ni EXE. Les quatre exports GitHub et le rendu GPU sur les appareils cibles sont à confirmer.
