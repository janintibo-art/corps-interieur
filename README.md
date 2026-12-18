# Corps Intérieur — V13
Encyclopédie interactive du corps humain, en français, 3D, pour écran et VR. Nom provisoire.

## État de cette livraison

**Projet source Godot, pas les binaires installables.** V13 est une étape vers un atlas pédagogique complet. Le catalogue contient 516 fiches introductives, dont les 206 os usuels du squelette adulte. Parmi ces fiches, 449 comportent un paragraphe anatomique supplémentaire. Le nombre d'os peut varier selon individus et conventions anatomiques.

Cette version intègre **498 maillages indépendants dérivés de BodyParts3D 3.0** (adulte masculin), totalisant 1 469 849 triangles exportés. Les 199 os sourcés sur les 206 os usuels comprennent les 106 os des mains et des pieds, ainsi que les deux scapulas. Les 299 maillages non osseux incluent la peau, 226 muscles ou groupes musculaires, la paroi cardiaque et les organes, vaisseaux et structures nerveuses des versions antérieures. Le cœur n'est pas encore complet : la géométrie principale est une paroi (FMA7274), les quatre cavités et la valve aortique restent schématiques. L'encéphale complet reste aussi schématique. Il manque encore les six osselets auditifs et le coccyx. Les systèmes musculaire et organiques restent incomplets ; les modèles féminins ne sont pas importés. Les limites et licences sont documentées et les formes schématiques sont identifiées. Ce logiciel n'est ni validé médicalement ni destiné au diagnostic.

La mise à jour V13 est incrémentale : appliquer au dépôt V12 (ne pas remplacer le projet entier par cette archive).

## Nouveautés V13 — Zoom, qualité graphique et muscles axiaux
- 40 nouveaux maillages du modèle masculin (48 STL contrôlés). Quatre régions : dos (14 entrées), thorax musculaire (8), abdomen (10), cou (14). Les six groupes du tronc V10 sont conservés. Les 458 maillages V12 restent inchangés.
- Écran : zoom continu par curseur, boutons et molette ; 100 % revient à la distance de cadrage ; déplacement latéral avec clic droit/milieu glissé. Sur téléphone, pincement à deux doigts et déplacement à deux doigts ; un doigt tourne ou sélectionne.
- PC : profils Éco, Équilibrée, Haute, Ultra. Ils modifient la résolution du viewport en Éco, l'anticrénelage MSAA, les ombres, l'éclairage ; les maillages sont identiques. Les préférences sont sauvegardées séparément.
- Téléphone : sélection automatique entre Éco et Équilibrée selon des échantillons de FPS, cible de 60 images/s ; aucune ombre dynamique. Les seuils restent à calibrer sur appareils.
- VR : zoom progressif, retour au cadrage, rotation autour du point étudié. Le joueur et sa caméra ne sont pas déplacés. Profil graphique indépendant PCVR / Quest ; Quest limité à 4× MSAA et sans ombres dynamiques. FPS indicatifs à l'écran et en VR. Les affichages réels et la fluidité doivent être contrôlés sur matériel.
- Consulter `docs/QUALITE_V13.md` pour la procédure de test comparative. Les réglages graphiques améliorent le rendu mais ne recréent pas la précision anatomique perdue lors de la réduction des modèles.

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
- La sélection des modèles par rayon est limitée au demi-espace conservé. Pour les primitives schématiques, les volumes de collision restent approximatifs ; utilisez la fiche ou faites pivoter le modèle si nécessaire.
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
- Deux régions détaillées (« Cœur · détails » et « Encéphale · détails ») donnent accès aux sous-structures et aux repères voisins en masquant les enveloppes générales. Les sous-structures V7 restent masquées dans la vue d'ensemble sauf si sélectionnées ; elles restent accessibles depuis le catalogue. Le filtre source retire les formes schématiques.
- 405 fiches proposent des liens entre structures associées ; choisir un lien ouvre et isole la structure, même si elle appartient à un autre système. Veines en bleu et artères en rouge (repères pédagogiques, non indication d’oxygénation).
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
```
Résultat attendu : TESTS_OK. Ce test n'établit pas le fonctionnement sur le matériel Android/XR.

## Arborescence
- data/catalog.json : catalogue en français et géométries de test.
- scripts/generate_catalog.py : générateur reproductible du catalogue.
- scripts/atlas_model.gd : modèles, couches, sélection, intégration glTF.
- scripts/flat.gd : interface écran.
- scripts/vr.gd : expérience immersive.
- export_presets.cfg / .github/workflows/build.yml : export Windows, Android, Windows VR et Meta Quest.
- models/male/ : 498 maillages GLB sous licence CC BY-SA 2.1 JP.
- data/bodyparts3d_manifest.json et data/bodyparts3d_v10_sources.json / data/bodyparts3d_v11_sources.json / data/bodyparts3d_v12_sources.json / data/bodyparts3d_v13_sources.json : identifiants FMA, provenance, empreintes et limites.
- scripts/validate_v10_assets.py, scripts/validate_v11_assets.py, scripts/validate_v12_assets.py et scripts/validate_v13_assets.py : contrôle du contenu des GLB V10 à V13 et de leur SHA-256.
- scripts/import_bodyparts3d.py : conversion reproductible des STL sources.
- docs/ : guide, feuille de route, sources et tests V13.

## Avertissement de qualité
Il reste à compléter les maillages, importer une morphologie féminine distincte et valider les descriptions auprès d'une personne qualifiée en anatomie. Les tests V13 sont logiques et incluent l'import des maillages et la sélection 3D. Aucune validation médicale ni essai sur appareil Android ou casque n'a été réalisé. Cette archive est une mise à jour des sources, sans APK ni EXE. Les quatre exports GitHub et le rendu GPU sur les appareils cibles sont à confirmer.
