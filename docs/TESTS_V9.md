# V9 — Vérifications locales
- Base V8 conservée : 310 fiches et 269 GLB inchangés, catalogue et manifeste identiques octet pour octet.
- Godot 4.8, import headless : pas d'erreurs de script. Test res://tests/smoke.gd : TESTS_OK (696 vérifications).
- V9 écran : position du plan transverse, sagittal et frontal, limites du curseur, inversion du demi-espace, application et restauration du matériau, sélection physique dans la partie conservée et refus des rayons dans la partie masquée. Les commandes du curseur suivent le modèle.
- Quiz : suspension et restauration de la coupe et conservation de l'état de l'atlas.
- VR : cycle des trois plans, déplacement et inversion, transformation du plan avec la rotation du modèle, désactivation. Scène testée sans casque.
- Tous les tests de la V8 sont conservés. La coupe ne génère pas de surfaces anatomiques de section ; les collisions des primitives schématiques demeurent approximatives.
- Les tests sont automatisés en mode headless : rendu du shader sur GPU, ergonomie sur écran tactile, compilation des quatre cibles sous Godot 4.4.1 et utilisation sur Quest 3 restent à vérifier.
