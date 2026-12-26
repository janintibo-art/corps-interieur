# V30 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V30 : 952 fiches, parties affichées sur demande, organe entier masqué quand une de ses parties est choisie, deux nouvelles régions (11 pièces chacune, écran et VR).
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v30_assets.py` : 34 GLB, 54 286 triangles, aucun de surface nulle ; parties contenues dans leur organe, réunion des parties égale à l'étendue de l'organe, ordre anatomique des parties.

Limites : les coupes sont placées à des repères anatomiques choisis sur le modèle masculin, puis reportées sur les mêmes triangles du modèle féminin. Les limites du pancréas suivent les proportions de l'atlas HuBMAP masculin ; la limite du processus unciné est approchée. Le côlon sigmoïde de la source est court. Pas de validation médicale.
À contrôler sur matériel : Quest.
