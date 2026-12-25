# V15 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

| Mesure | V14 | V15 |
|---|---:|---:|
| Création de l'interface et de l'atlas (sans carte graphique) | 4,0 s | 0,9 s |
| Mémoire ajoutée par cette étape | 817 Mo | 113 Mo |

Ces mesures viennent d'un ordinateur, pas d'un téléphone. La première sélection sur le corps musculaire complet prend environ 0,1 s, le temps de construire les formes touchées ; les suivantes environ 3 ms.

- `tests/smoke.gd` : TESTS_OK, avec les contrôles V15 (dents, côtés, recherche, absence de collision au démarrage, collision limitée au maillage HD affiché).
- `tests/ui_phone_v15.gd` : PHONE_OK. Chaque volet tient dans 914 × 411 et 731 × 411 unités, la liste suit le doigt, le bouton Retour annule étape par étape.
- `tests/ui_layout_v13.gd` : LAYOUT_OK pour le PC.
- Gestes simulés par de vrais événements tactiles : défilement des trois volets, rotation, sélection.
- `scripts/validate_v15_assets.py` : 48 GLB, 109 020 triangles, aucun triangle de surface nulle. Les 559 maillages précédents sont inchangés.
- APK Android exporté et signé localement : 607 maillages standard, aucun maillage HD.

À contrôler sur matériel : fluidité et lisibilité sur un vrai téléphone, encoche, Quest 3 et PCVR. Pas de validation médicale.
