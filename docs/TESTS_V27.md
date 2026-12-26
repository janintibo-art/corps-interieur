# V27 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V27 : 884 fiches, pièces du larynx affichées sur demande, trachée masquée quand le cricoïde est choisi, région du larynx (19 pièces, écran et VR), origine masculine des muscles indiquée chez la femme.
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v27_assets.py` : 34 GLB, 51 541 triangles, aucun de surface nulle ; latéralité, ordre de bas en haut et d'avant en arrière.
- Ajustement sur le cartilage thyroïde et le haut de la trachée : écart médian d'environ 1 mm, 90 % sous 4,6 mm. Cette mesure compte aussi les faces internes, que l'ajustement ignore.

Limites : chez la femme, les muscles ajustés dépassent un peu l'épiglotte et entrent par endroits dans le cricoïde. Pas de validation médicale.
À contrôler sur matériel : fluidité sur téléphone et Quest.
