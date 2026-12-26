# V23 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V23 : 832 fiches, conduits déférents visibles et à l'intérieur de la peau, région Prostate · zones et conduits (8 pièces), prostate entière masquée quand une zone est choisie, région absente chez la femme.
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v23_assets.py` : 7 GLB, 21 344 triangles, aucun de surface nulle ; zones contenues dans la prostate, côtés, trajet du conduit déférent.
- Contacts mesurés : conduit déférent à moins de 0,5 mm de l'épididyme et à moins de 0,7 mm du canal éjaculateur ; canal éjaculateur au contact de l'urètre. L'axe du conduit déférent ne traverse ni os, ni vessie, ni prostate, ni vésicule (mesure approchée).

Limites : la prostate de l'atlas a une autre forme que celle de l'application. Ses zones sont étirées de 0,7 à 1,3 fois selon l'axe : leurs proportions sont approchées. Pas de validation médicale.
À contrôler sur matériel : fluidité sur téléphone et Quest.
