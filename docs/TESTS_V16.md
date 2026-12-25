# V16 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK, avec les contrôles V16 (régions, teintes, disposition, voie visuelle, enveloppe masquée).
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v16_assets.py` : 64 GLB, 230 081 triangles, aucun triangle de surface nulle. Les 607 maillages précédents sont inchangés.
- Rendus contrôlés à l'œil sous plusieurs angles, surface et profondeur, avec un rendu logiciel.

À contrôler sur matériel : fluidité de la région Encéphale · surface sur téléphone et Quest. Pas de validation médicale.
