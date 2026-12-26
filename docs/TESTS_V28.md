# V28 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V28 : 916 fiches, pièces affichées sur demande, poumon entier du même côté masqué quand une pièce est choisie, quatre nouvelles régions (5, 7, 14 et 13 pièces, écran et VR).
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v28_assets.py` : 64 GLB, 229 952 triangles, aucun de surface nulle ; segments contenus dans leur lobe, position relative des segments.
- Les cinq lobes ont été comparés aux STL de BodyParts3D : mêmes empreintes, mêmes limites, hors quelques triangles isolés de la source, laissés de côté.
- Ajustement du dessin des segments sur les lobes : écart médian d'environ 2 mm, 90 % sous 6 mm.

Limites : la limite entre deux segments est un calcul, pas un relevé, surtout à l'intérieur du poumon. Les bronches sont coupées à l'entrée du volume des lobes, donc pas exactement à la division des bronches. Le poumon féminin est celui de l'homme, adapté ; seul le tracé de ses segments vient de l'atlas féminin. Pas de validation médicale.
À contrôler sur matériel : fluidité sur téléphone et Quest.
