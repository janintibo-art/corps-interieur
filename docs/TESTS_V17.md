# V17 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V17 : 676 maillages chargés, limites et côtés, chaque pièce dans la boîte de la silhouette, origine et source, régions détaillées, filtre.
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v17_assets.py` : 676 GLB, 2 171 415 triangles, aucun de surface nulle ; mêmes triangles que l'homme pour les pièces adaptées. Les maillages masculins sont inchangés.
- Bassin : les volumes de la vessie, de l'utérus, des trompes, des ovaires et du vagin ne recouvrent ni le rectum ni les os ; recouvrement avec le côlon de 0,2 cm³.
- Changement de sexe : environ 1 s sur ordinateur avec un rendu logiciel.

À contrôler sur matériel : fluidité et durée du changement de sexe sur téléphone et Quest. Quelques muscles superficiels affleurent la peau. Pas de validation médicale.
