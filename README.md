# Corps Intérieur — V10
Encyclopédie interactive du corps humain, en français, 3D, pour écran et VR. Nom provisoire.

## État de cette livraison

**Projet source Godot, pas les binaires installables.** V10 est une étape vers un atlas pédagogique complet. Le catalogue contient 310 fiches introductives, dont les 206 os usuels du squelette adulte. Parmi ces fiches, 243 comportent un paragraphe anatomique supplémentaire. Le nombre d'os peut varier selon individus et conventions anatomiques.

Cette version intègre **292 maillages indépendants dérivés de BodyParts3D 3.0** (adulte masculin), totalisant 753 184 triangles exportés. Les 199 os sourcés sur les 206 os usuels comprennent les 106 os des mains et des pieds, ainsi que les deux scapulas. Les 93 maillages non osseux incluent la peau, vingt muscles ou groupes musculaires, la paroi cardiaque et les organes, vaisseaux et structures nerveuses des versions antérieures. Le cœur n'est pas encore complet : la géométrie principale est une paroi (FMA7274), les quatre cavités et la valve aortique restent schématiques. L'encéphale complet reste aussi schématique. Il manque encore les six osselets auditifs et le coccyx. Les systèmes musculaire et organiques restent incomplets ; les modèles féminins ne sont pas importés. Les limites et licences sont documentées et les formes schématiques sont identifiées. Ce logiciel n'est ni validé médicalement ni destiné au diagnostic.

La mise à jour V10 est incrémentale : appliquer au dépôt V9 (ne pas remplacer le projet entier par cette archive).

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
- 128 fiches proposent des liens entre structures associées ; choisir un lien ouvre et isole la structure, même si elle appartient à un autre système. Veines en bleu et artères en rouge (repères pédagogiques, non indication d’oxygénation).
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
- models/male/ : 292 maillages GLB sous licence CC BY-SA 2.1 JP.
- data/bodyparts3d_manifest.json et data/bodyparts3d_v10_sources.json : identifiants FMA, provenance, empreintes et limites.
- scripts/validate_v10_assets.py : contrôle du contenu des nouveaux GLB et de leur SHA-256.
- scripts/import_bodyparts3d.py : conversion reproductible des STL sources.
- docs/ : guide, feuille de route, sources et tests V10.

## Avertissement de qualité
Il reste à compléter les maillages, importer une morphologie féminine distincte et valider les descriptions auprès d'une personne qualifiée en anatomie. Les tests V10 sont logiques et incluent l'import des maillages et la sélection 3D. Aucune validation médicale ni essai sur appareil Android ou casque n'a été réalisé. Cette archive est une mise à jour des sources, sans APK ni EXE. Les quatre exports GitHub et le rendu GPU sur les appareils cibles sont à confirmer.
