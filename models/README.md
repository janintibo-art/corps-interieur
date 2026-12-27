# Maillages anatomiques — V37

Le moteur propose un point d'intégration : un fichier `models/<identifiant>.glb` (par exemple `models/heart.glb`) remplace les primitives de la fiche associée. Un fichier `models/male/<identifiant>.glb` ou `models/female/<identifiant>.glb` a priorité pour cette morphologie.

Contrat : glTF 2.0 binaire, géométrie dans le repère du corps (mètres, Y vers le haut, Z antérieur, X positif vers la gauche du sujet vu de face), origine du modèle à la plante des pieds, corps de référence d'environ 1,8 m. Un maillage distinct par structure, avec un identifiant persistant. Les sous-maillages récupèrent la couleur de leur système et une collision de sélection triangulée. Le cadrage V7 utilise les limites 3D des maillages importés.

La V32 ajoute 8 GLB par corps : 2 lobes du thymus tirés de BodyParts3D (`data/lymphatic_v32_manifest.json`), 2 amygdales et 4 pièces d'un ganglion lymphatique tirées de HuBMAP.

La V31 ajoute 12 GLB par corps pour les muscles des yeux (`scripts/build_eye_muscles.py`), tirés des atlas HuBMAP masculin et féminin.

La V30 ajoute 17 GLB par corps, découpés dans BodyParts3D : pancréas, duodénum, jéjunum, iléon et côlon (`data/digestive_v30_manifest.json`).

La V29 ajoute 19 GLB par corps pour le foie : 8 segments découpés dans BodyParts3D (`data/liver_v29_manifest.json`), 7 conduits et 4 veines de HuBMAP.

La V28 ajoute 32 GLB par corps pour les poumons : lobes, segments et bronches, découpés dans BodyParts3D (`data/lungs_v28_manifest.json`).

La V27 ajoute 17 GLB par corps pour le larynx (`scripts/build_larynx.py`). Chez la femme, les 11 muscles viennent de l'atlas masculin (origine `male_atlas` dans le manifeste).

La V26 ajoute 12 GLB par corps pour l'intérieur des reins (`scripts/build_kidneys.py`), tirés des mêmes atlas HuBMAP.

La V25 ajoute 22 GLB par corps pour l'intérieur des yeux (`scripts/build_eyes.py`), tirés des atlas HuBMAP masculin et féminin.

La V24 ajoute les quatre cavités du cœur et le septum, découpés dans FMA7274 (`data/heart_v24_manifest.json`), pour les deux corps.

La V36 remplace les quatre valves du cœur par des valves reconstituées (`scripts/build_valves.py`, `data/valves_v36_manifest.json`). Le maillage est fermé ; TEXCOORD_0 et TEXCOORD_1 contiennent le chemin de chaque sommet vers la position ouverte (mètres x 20), COLOR_0 la normale ouverte.

La V23 ajoute 7 GLB masculins de l'atlas HuBMAP : conduits déférents et éjaculateurs, zones de la prostate.

La V22 ajoute 5 GLB masculins de BodyParts3D : urètre, épididymes et vésicules séminales (`data/bodyparts3d_v22_sources.json`).

La V21 ajoute la moelle épinière et ses segments : 31 GLB masculins et 30 féminins issus des atlas HuBMAP.

La V20 ajoute 16 GLB masculins et 27 féminins issus des atlas HuBMAP (`data/hubmap_male_manifest.json`, `data/female_manifest.json`).

La V19 ajoute 20 GLB (plancher pelvien, ligaments, membranes interosseuses, ligne blanche) et le coccyx, décrits dans `data/bodyparts3d_v19_sources.json`. Le champ `cut` indique le plan qui sépare le sacrum du coccyx, soudés dans FMA16202 : `sacrum.glb` est donc le seul maillage antérieur modifié.

La V18 ajoute 50 GLB (disques, cartilages costaux, muscles de la respiration) décrits dans `data/bodyparts3d_v18_sources.json`. Le champ `half` désigne les pièces dont on ne garde qu'un côté : les intercostaux droits et gauches partagent un même STL, et quelques cartilages portaient des fragments parasites du côté opposé.

La V14 contient 559 GLB standard dont les 498 précédents inchangés et 61 nouveaux maillages du visage, de la mastication et du cou. Les 69 STL contrôlés sont documentés dans `data/bodyparts3d_v14_sources.json`. Le modèle masculin uniquement reste représenté. Les 22 GLB dans `models/hd/` sont des variantes plus détaillées provenant des STL identiques, avec réduction moindre ; ils ne sont pas de nouvelles structures. La géométrie active sert au rendu, aux collisions et aux limites des objets. Les deux ensembles sont sous CC BY-SA 2.1 Japan.

La V13 fournit 498 GLB, dont les 458 précédents conservés et 40 maillages supplémentaires du tronc et du cou. Les 48 STL sources sont documentés dans `data/bodyparts3d_v13_sources.json`. Les maillages V13 du dos et de l'abdomen visent jusqu'à 6000 triangles par structure, ceux du thorax et du cou jusqu'à 4000, avant contrôle des exports réels ; les réglages graphiques ne changent pas leur géométrie. Les trapèzes et longs du cou sont des assemblages des trois portions de chaque côté. Le modèle féminin reste schématique.

La V12 contient 458 GLB issus de BodyParts3D 3.0, dont les 366 de la V11 inchangés et 92 nouveaux muscles ou groupes du bassin, des jambes et des pieds. Les 96 STL sources V12, leurs empreintes et regroupements sont documentés dans `data/bodyparts3d_v12_sources.json`. Les maillages V12 restent sous CC BY-SA 2.1 Japan. Les détails musculaires exigent une géométrie de la morphologie sélectionnée.

La V11 contient 366 GLB issus de BodyParts3D 3.0, dont les 292 de la V10 inchangés et les 74 nouveaux muscles ou groupes des membres supérieurs. Les 86 STL V11, leurs noms, tailles, Git SHA et SHA-256, ainsi que leur regroupement, sont documentés dans `data/bodyparts3d_v11_sources.json`. Les maillages sont adaptés au modèle adulte masculin et restent sous CC BY-SA 2.1 Japan. Les groupes intrinsèques de la main sont proposés selon les assemblages de la source.

La V10 contenait 292 GLB de BodyParts3D 3.0, placés uniquement dans `models/male/`. Elle ajoute 23 maillages : la peau, la scapula gauche, la paroi du cœur et les vingt muscles ou groupes musculaires du catalogue. Les 269 GLB précédents sont conservés. Le cœur n'est pas complet ; la paroi (FMA7274) est sélectionnable séparément des sous-structures du cœur de V7. Les cavités cardiaques, la valve aortique et le modèle global de l'encéphale restent schématiques. Le squelette compte 199 os sourcés sur 206. Les sources (51 STL pour V10), leurs noms, tailles, Git SHA et SHA-256 sont vérifiables dans `data/bodyparts3d_v10_sources.json`. Le nombre de triangles réel de chaque export V10 et l'empreinte du GLB sont consignés dans `data/bodyparts3d_manifest.json`.

Les modèles musculaires composites réunissent uniquement les portions recensées dans le manifeste. La peau source contient des surfaces internes et n'est pas étanche. La réduction conserve le repère commun et la morphologie générale mais ne garantit ni la topologie médicale ni une fidélité clinique. Le contrôle GLB ne détecte pas les auto-intersections ni les défauts anatomiques. Les fichiers dérivés du miroir restent sous CC BY-SA 2.1 Japan. Voir `LICENSE_BODY_PARTS_3D.txt` et les sources.

Les autres structures sont encore des approximations inventées. Le dossier `female` contient 949 maillages décrits dans `data/female_manifest.json`, réels ou adaptés. Le filtre « Maillages anatomiques seuls » permet d'écarter les formes schématiques. Les limites des maillages importés ont été vérifiées par rapport au manifeste, mais la fidélité morphologique n'a pas été validée par un professionnel. Les maillages importés sont normalisés ensemble, sans garantir une échelle clinique individuelle.

Ne pas importer de modèles sans vérifier la licence, la qualité, les côtés, l'échelle et les droits de redistribution. Voir docs/ROADMAP.md.

Les nouvelles structures fines V11 exigent un GLB de la morphologie sélectionnée ; sans modèle disponible, aucune primitive de secours n’est inventée.

La conversion incrémentale accepte `--only-new` pour conserver les exports des versions précédentes validés.
