# Corps Intérieur — V9
Encyclopédie interactive du corps humain, en français, 3D, pour écran et VR. Nom provisoire.

## État de cette livraison

**Projet source Godot, pas les binaires installables.** V9 est une étape vers un atlas pédagogique complet. Le catalogue contient 310 fiches introductives, dont les 206 os usuels du squelette adulte. Parmi ces fiches, 222 comportent un paragraphe anatomique supplémentaire. Le nombre d'os peut varier selon individus et conventions anatomiques.

Cette version intègre 269 maillages indépendants dérivés de BodyParts3D 3.0 (adulte masculin), avec 551 503 triangles au total. Les sources, transformations et licences sont documentées dans `models/LICENSE_BODY_PARTS_3D.txt` et dans le manifeste. Les 106 os des mains et des pieds sont désormais tous maillés, et 198 des 206 os usuels du squelette le sont. 71 maillages concernent d’autres structures, dont les poumons assemblés à partir de leurs lobes, l’arbre bronchique, le pancréas, l’intestin grêle, le côlon, les uretères, des vaisseaux et des structures nerveuses. La V7 ajoute 19 maillages source : artères coronaires droite et gauche (segments disponibles), sinus coronaire, grande veine cardiaque, valves mitrale, tricuspide et pulmonaire, muscles papillaires des deux ventricules, thalamus, hippocampes, amygdales, lobes occipitaux, hypothalamus et aqueduc cérébral. Le cœur complet et l’encéphale complet restent schématiques ; la valve aortique et les quatre cavités cardiaques sont des repères schématiques. Les vaisseaux et certains assemblages de primitives sont partiels. Il manque les six osselets auditifs, le coccyx et la scapula gauche dans la géométrie sourcée. Les structures non importées et le mannequin féminin demeurent schématiques ; les géométries réelles et schématiques sont distinguées dans les fiches et par un filtre. Les relations entre ces deux familles de géométrie restent approximatives. Le logiciel n'est ni validé médicalement ni destiné au diagnostic.

La mise à jour V9 est incrémentale : appliquer au dépôt V8 (ne pas remplacer le projet entier par cette archive). Les modèles et les 310 fiches anatomiques hérités de V7 sont inchangés.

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
- 84 fiches proposent des liens entre structures associées ; choisir un lien ouvre et isole la structure, même si elle appartient à un autre système. Veines en bleu et artères en rouge (repères pédagogiques, non indication d’oxygénation).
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
- models/male/ : 269 maillages GLB sous licence CC BY-SA 2.1 JP.
- data/bodyparts3d_manifest.json : identifiants FMA, provenance, empreintes et limites.
- scripts/import_bodyparts3d.py : conversion reproductible des STL sources.
- docs/ : guide, feuille de route, sources et tests V9.

## Avertissement de qualité
Il reste à compléter les maillages, importer une morphologie féminine distincte et valider les descriptions auprès d'une personne qualifiée en anatomie. Les tests V9 sont logiques et incluent l'import des maillages et la sélection 3D. Aucune validation médicale ni essai sur appareil Android ou casque n'a été réalisé. Cette archive est une mise à jour des sources, sans APK ni EXE. Les quatre exports GitHub et le rendu GPU sur les appareils cibles sont à confirmer.
