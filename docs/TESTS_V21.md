# V21 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V21 : 820 fiches, région des segments sur les deux corps et en VR, moelle entière masquée quand un segment est choisi.
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v21_assets.py` : 61 GLB, aucun triangle de surface nulle.
- Position : aucun sommet mesuré dans un os (mesure approchée). La moelle finit en face de L2 chez l'homme et de L1 chez la femme.

Limites : la mise en place est approchée et n'a pas de validation médicale. L'atlas féminin n'a pas de segment S5. De fines jointures entre segments restent visibles de près.
À contrôler sur matériel : fluidité sur téléphone et Quest.
