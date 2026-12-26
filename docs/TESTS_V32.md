# V32 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V32 : 972 fiches, lobes affichés sur demande, amygdales montrées avec la gorge, capsule du ganglion transparente, trois nouvelles régions (écran et VR).
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v32_assets.py` : 16 GLB, aucun triangle de surface nulle ; amygdales entre l'os hyoïde et le palais, médulla dans la capsule, ganglion devant la colonne.

Limites : la position des amygdales est déduite des os voisins, car la langue et la paroi de la gorge manquent. Elles sont réduites à 76 à 89 % de leur taille dans l'atlas. La place du ganglion est un choix. Le cortex du ganglion n'est pas dans la source. Pas de validation médicale.
À contrôler sur matériel : Quest.
