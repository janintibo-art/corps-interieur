# V5 — Vérifications locales
- 211 maillages sourcés, 326 412 triangles ; 198 os sur 206 et 106 os des mains/pieds (27 par main, 26 par pied), 13 autres structures. 113 GLB ajoutés sans réécrire les 98 de V4.
- Vérification des dimensions et coordonnées contre le manifeste ; latéralité vérifiée par signe de X pour les mains/pieds ; aperçu du squelette importé dans Blender. 
- Catalogue : 259 identifiants ; 150 fiches disposent de paragraphes supplémentaires. Recherche par synonyme, accents et FMA. Correction du catalogue vide quand aucun mot n'est recherché.
- Test local Godot 4.8 : import et TESTS_OK. Tests de sélection par collision du fémur et d'une phalange du pied, filtres, régions, cadrage, isolation, recherche, retour au corps entier et navigation VR simulée.
- Modèles sources : 8 os manquants (6 osselets auditifs, coccyx, scapula gauche non récupérée), encore schématiques ; aucun vrai maillage féminin. Pas de validation médicale.
- CI Godot 4.4.1 inchangée hors nom des artefacts ; les quatre builds V5 sont à vérifier. Les performances et l'ergonomie matérielles (Android, Quest 3, PCVR) n'ont pas été mesurées.
