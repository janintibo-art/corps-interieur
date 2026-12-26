# V24 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V24 : 833 fiches, cavités et septum contenus dans le cœur, origine et note de découpe affichées, région Cœur · valves et septum (7 pièces), valve aortique féminine réelle.
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v24_assets.py` : 12 GLB, 96 816 triangles, aucun de surface nulle ; position relative des cavités, du septum et des valves.
- Volume de la paroi en voxels : 287 ml, contre 286 ml pour le maillage source. Volume intérieur mesuré : ventricule gauche 125 ml, ventricule droit 148 ml, atrium droit 107 ml (avec la fin des veines caves), atrium gauche 79 ml.

Limites : la limite entre deux pièces est un calcul (cavité la plus proche), pas une frontière anatomique relevée. Le cœur féminin est celui de l'homme, adapté ; seule sa valve aortique est féminine. La valve aortique est mise à l'échelle de l'aorte (1,27 fois chez l'homme, 0,95 chez la femme). Pas de validation médicale.
À contrôler sur matériel : fluidité sur téléphone et Quest.
