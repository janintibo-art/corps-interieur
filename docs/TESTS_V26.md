# V26 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V26 : 867 fiches, pièces du rein affichées sur demande, rein entier du même côté masqué quand une pièce est choisie, uretère masqué pour les calices et le bassinet, régions Rein droit et Rein gauche (6 pièces chacune, écran et VR).
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v26_assets.py` : 24 GLB, 211 068 triangles, aucun de surface nulle ; pièces contenues dans le rein, pyramides contenues dans le cortex.
- Ajustement : écart entre la capsule de l'atlas et la surface du rein de l'application, médiane de 0,5 à 0,6 mm, 90 % sous 1,3 mm.

Limites : les pièces internes suivent la déformation de la capsule, leur position exacte dans ce rein n'est pas mesurée. Le bassinet de l'atlas ne se raccorde pas exactement à l'uretère de BodyParts3D. Le rein féminin entier reste celui de l'homme, adapté. Pas de validation médicale.
À contrôler sur matériel : fluidité sur téléphone et Quest.
