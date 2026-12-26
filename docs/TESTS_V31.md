# V31 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V31 : 964 fiches, muscles affichés sur demande, l'œil reste affiché quand un muscle est choisi, nouvelle région (23 pièces, écran et VR).
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v31_assets.py` : 24 GLB, aucun triangle de surface nulle ; position de chaque muscle autour de l'œil, attache au fond de l'orbite.

Limites : le globe de l'application est environ 1,3 fois trop grand, et l'orbite laisse 12 à 17 mm derrière lui au lieu de 28. Les muscles y sont plus courts et plus courbés que dans la réalité, et touchent l'os par endroits. Les atlas utilisent le même modèle d'œil pour l'homme et la femme. Releveur de la paupière et trochlée absents des sources. Pas de validation médicale.
À contrôler sur matériel : Quest.
