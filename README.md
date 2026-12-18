# Corps Intérieur — V1
Encyclopédie interactive du corps humain, en français, 3D, pour écran et VR. Nom provisoire.

## État de cette livraison

**Projet source Godot, pas les binaires installables.** V1 est un prototype pédagogique du moteur d'exploration, non un atlas médical abouti. Les 254 fiches de démarrage comprennent les 206 os du squelette adulte de référence, 20 muscles de démonstration et 28 autres structures (dont des organes et la peau). Les noms, fonctions et localisations constituent une introduction ; 8 fiches comportent un niveau de détail supplémentaire. Le nombre habituel de 206 os peut varier selon individus et conventions anatomiques.

Toutes les géométries sont des primitives schématiques originales, volontairement signalées comme telles. Elles ne représentent ni des scans ni des modèles anatomiques validés. Les deux morphologies sont des mannequins de travail avec un sous-ensemble des organes reproducteurs ; le squelette et la majorité des systèmes sont partagés. Pas de diagnostic ni de conseil médical. Aucun contenu provenant de patients.

## Fonctionnalités écran
- Homme / Femme, rotation libre, vues face/dos/profil, zoom, peau/muscles/organes/squelette.
- Activation indépendante de 11 systèmes, sélection de structures via clic/toucher ou catalogue.
- Recherche par nom ou région (accents facultatifs), filtre par système.
- Fiche liée au modèle : localisation, fonction, structure, détail le cas échéant, lien bibliographique.
- Surbrillance, isolement, masquage individuel réversible, restauration, cadrage sur l'élément.
- Interface paysage, souris/toucher simulé, catalogue entièrement hors connexion. Ouvrir un lien bibliographique nécessite Internet.

## VR expérimentale
- Projet partagé ; scène OpenXR distincte, origine/caméra/sticks.
- Mannequin 3D en face du visiteur, pièces sélectionnables via rayon et gâchette.
- Panneaux spatiaux : couches, organes, squelette, sexe, isolation, masquage, rotation, zoom, restauration.
- Précédent/suivant dans le système actif, pagination des fiches longues.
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
- scripts/generate_catalog.py : générateur reproductible des données V1.
- scripts/atlas_model.gd : modèles, couches, sélection, intégration glTF.
- scripts/flat.gd : interface écran.
- scripts/vr.gd : expérience immersive.
- export_presets.cfg / .github/workflows/build.yml : export Windows, Android, Windows VR et Meta Quest.
- docs/ : guide, feuille de route et sources.

## Avertissement de qualité
Il faut remplacer les formes primitives par des réseaux de maillages indépendants et valider les descriptions auprès d'une personne qualifiée en anatomie avant de présenter l'application comme une référence. Les tests V1 sont logiques, pas une validation médicale, graphique ou matérielle. Aucun modèle importé, APK ni EXE n'est présent dans le ZIP.
