# V18 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V18 : 743 fiches, 206 os sans compter les cartilages et les disques, ordre des 23 disques de haut en bas, côté de chaque pièce, trois régions sur écran et en VR, une version Super HD par maillage masculin.
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v18_assets.py` : 50 GLB, 124 228 triangles, aucun de surface nulle. Les GLB des versions précédentes sont inchangés.
- `scripts/validate_super_assets.py` : 721 maillages Super HD. `scripts/validate_v17_assets.py` : 726 maillages féminins.
- Identification contrôlée par la géométrie : chaque disque touche bien ses deux vertèbres, chaque cartilage 1 à 7 sa côte et le sternum, la pièce 8-10 les côtes 8, 9 et 10.

À contrôler sur matériel : fluidité sur téléphone et Quest. Pas de validation médicale.
