# V13 — Vérifications locales
- 458 GLB V12 et leurs entrées du manifeste conservés à l'identique ; 476 anciens identifiants et géométries primitives conservés.
- 48 fichiers STL vérifiés par taille, Git SHA et SHA-256 ; conversion Blender 4.3.2 en 40 GLB, 239 734 triangles réellement exportés. Global : 498 maillages, 1 469 849 triangles.
- validate_v13_assets.py : en-têtes GLB, indices, positions/normales finies, triangles, empreintes et absence de triangles de surface nulle. Ce contrôle n'établit ni l'étanchéité des surfaces, ni l'absence d'auto-intersections, ni la fidélité médicale.
- Godot 4.8 headless : 1 638 vérifications réussies (TESTS_OK), y compris latéralité, associations, quatre régions, zoom et pincement synthétique, invariance du pivot VR, quatre profils PC, trois niveaux Quest, adaptation téléphone et sauvegarde des préférences.
- ui_layout_v13.gd : contrôle de l'encombrement des commandes principales au format logique 1280×720, LAYOUT_OK.
- Rendu Blender de vérification des véritables GLB : apercu_maillages_v13.png (vues avant/arrière des muscles du tronc et du cou V10/V13 avec repères osseux). Ce n'est pas une capture du rendu Godot. BodyParts3D © DBCLS, dérivé CC BY-SA 2.1 JP.
- Les effets réels du MSAA, des ombres, le tactile physique, les performances GPU/thermiques et le casque restent à tester. Les quatre exports GitHub Godot 4.4.1 restent à confirmer. Les modèles et fiches ne sont pas validés médicalement.
