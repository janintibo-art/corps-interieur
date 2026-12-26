# V25 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V25 : 855 fiches, pièces de l'œil affichées sur demande, globes entiers masqués quand une pièce est choisie, régions Œil droit et Œil gauche (11 pièces chacune, écran et VR), cornée transparente avec et sans coupe.
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v25_assets.py` : 44 GLB, 248 314 triangles, aucun de surface nulle ; couches emboîtées, ordre d'avant en arrière, papille du côté du nez.
- Échelle : 1,36 chez l'homme et 1,31 chez la femme, pour rejoindre les globes de l'application (rayon 16,6 et 16,0 mm, contre environ 12 mm dans la réalité).

Limites : la papille optique est environ 5 mm plus bas que l'entrée du nerf optique de BodyParts3D. Les atlas utilisent le même modèle d'œil pour l'homme et la femme. Muscles oculomoteurs non représentés (corrigé depuis : ils existent dans les atlas HuBMAP et sont ajoutés en V31). Pas de validation médicale.
À contrôler sur matériel : fluidité et transparence sur téléphone et Quest.
