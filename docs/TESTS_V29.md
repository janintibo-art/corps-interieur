# V29 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V29 : 935 fiches, pièces affichées sur demande, foie masqué quand un segment, un conduit ou une veine est choisi, pancréas masqué pour ses conduits, deux nouvelles régions (12 pièces chacune, écran et VR).
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v29_assets.py` : 38 GLB, 117 791 triangles, aucun de surface nulle ; segments contenus dans le foie, position relative des segments, des veines et des conduits.
- Ajustement : écart médian de 3,1 mm pour le foie (90 % sous 7,3 mm), 1,2 à 1,4 mm pour la vésicule biliaire, 1,9 à 2,7 mm pour le pancréas.

Limites : la limite entre deux segments est un calcul, pas un relevé. Chez la femme, le conduit pancréatique sort un peu du pancréas et les veines hépatiques sont courtes dans la source. Le segment II de l'atlas féminin porte un autre nom dans la source ; il a été reconnu par sa position. Pas de validation médicale.
À contrôler sur matériel : fluidité sur téléphone et Quest.
