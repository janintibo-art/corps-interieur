# Corps Intérieur — V6
Encyclopédie interactive du corps humain, en français, 3D, pour écran et VR. Nom provisoire.

## État de cette livraison

**Projet source Godot, pas les binaires installables.** V6 est une étape vers un atlas pédagogique complet. Le catalogue contient 286 fiches introductives, dont les 206 os usuels du squelette adulte. Parmi ces fiches, 198 comportent un paragraphe anatomique supplémentaire. Le nombre d'os peut varier selon individus et conventions anatomiques.

Cette version intègre 250 maillages indépendants dérivés de BodyParts3D 3.0 (adulte masculin), avec 482 886 triangles au total. Les sources, transformations et licences sont documentées dans `models/LICENSE_BODY_PARTS_3D.txt` et dans le manifeste. Les 106 os des mains et des pieds sont désormais tous maillés, et 198 des 206 os usuels du squelette le sont. 52 maillages concernent d’autres structures, dont les poumons assemblés à partir de leurs lobes, l’arbre bronchique, le pancréas, l’intestin grêle, le côlon, les uretères, des vaisseaux et des structures nerveuses. Le cœur complet et l’encéphale complet restent schématiques ; les vaisseaux sont parfois partiels. Il manque les six osselets auditifs, le coccyx et la scapula gauche dans la géométrie sourcée. Les structures non importées et le mannequin féminin demeurent schématiques ; les géométries réelles et schématiques sont distinguées dans les fiches et par un filtre. Les relations entre ces deux familles de géométrie restent approximatives. Le logiciel n'est ni validé médicalement ni destiné au diagnostic.

La mise à jour V6 est incrémentale : appliquer au dépôt V5 (ne pas remplacer le projet entier par cette archive).

## Fonctionnalités écran
- Homme / Femme, rotation libre, vues face/dos/profil, zoom, peau/muscles/organes/squelette.
- Activation indépendante de 11 systèmes, sélection de structures via clic/toucher ou catalogue. Raccourcis régionaux : tête, thorax et rachis, chaque main et chaque pied, organes de la tête et du cou, thorax, abdomen et bassin. Cadrage sur la région et filtrage du catalogue correspondant.
- 60 fiches proposent des liens entre structures associées ; choisir un lien ouvre et isole la structure, même si elle appartient à un autre système. Veines en bleu et artères en rouge (repères pédagogiques, non indication d’oxygénation).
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
- models/male/ : 250 maillages GLB sous licence CC BY-SA 2.1 JP.
- data/bodyparts3d_manifest.json : identifiants FMA, provenance, empreintes et limites.
- scripts/import_bodyparts3d.py : conversion reproductible des STL sources.
- docs/ : guide, feuille de route, sources et tests V6.

## Avertissement de qualité
Il reste à compléter les maillages, importer une morphologie féminine distincte et valider les descriptions auprès d'une personne qualifiée en anatomie. Les tests V6 sont logiques et incluent l'import des maillages et la sélection 3D. Aucune validation médicale ni essai sur appareil Android ou casque n'a été réalisé. Cette archive est une mise à jour des sources, sans APK ni EXE.
