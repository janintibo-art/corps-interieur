# V34 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK, avec les trois rubriques sur écran et en VR, et la longueur de toutes les pages VR (15 lignes au plus).
- `tests/ui_layout_v13.gd` : LAYOUT_OK. `tests/ui_phone_v15.gd` : PHONE_OK. Captures de la fiche sur téléphone et du panneau VR relues.
- `scripts/validate_v34_fiches.py` : 113 organes, 162 fiches, textes courts, mêmes rubriques à droite et à gauche.
- Le catalogue garde les mêmes 972 fiches ; seuls les champs `mechanism`, `facts` et `clinical` changent.
- VR : le texte passait sous les boutons de zoom. Le panneau est déplacé, son texte est un peu plus petit et les longs textes continuent sur la page suivante.

Limites : textes non validés médicalement. Panneau VR non essayé dans un casque.
