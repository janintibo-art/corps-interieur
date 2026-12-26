# V19 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V19 : 763 fiches, 206 os dont 200 sourcés, côté de chaque pièce, régions du bassin et du plancher pelvien sur écran et en VR.
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v19_assets.py` : 21 GLB, aucun triangle de surface nulle ; sacrum et coccyx se touchent sans se recouvrir.
- `scripts/validate_super_assets.py` : 742 maillages Super HD masculins, 738 féminins (peau comprise).
- Seul maillage antérieur modifié : le sacrum, dont le coccyx est détaché (plan à 0,888 m, section la plus étroite).

## Plancher pelvien féminin
Les muscles sont les mêmes dans les deux sexes, pas leurs proportions. Les pièces masculines sont portées aux proportions féminines, puis comparées aux organes réels de l'atlas HuBMAP (volumes communs, côté droit, pas de 1,5 mm) :
- aucun recouvrement avec le vagin, l'utérus et la vessie : ils passent dans l'ouverture centrale ;
- recouvrement avec le rectum de 0,7 cm³ au plus par muscle (0,8 cm³ chez l'homme, où la source les fait déjà se toucher).

Les fiches signalent que ce n'est pas un plancher pelvien féminin réel.

À contrôler sur matériel : fluidité sur téléphone et Quest. Pas de validation médicale.
