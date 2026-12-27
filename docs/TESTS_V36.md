# V36 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK, avec le rôle des valves, le chemin d'ouverture conservé à l'import et l'absence d'ouverture simultanée des valves d'entrée et de sortie. `tests/ui_layout_v13.gd` : LAYOUT_OK. `tests/ui_phone_v15.gd` : PHONE_OK.
- `scripts/validate_v36_valves.py` : 8 valves, anneau immobile, feuillets joints en position fermée et écartés en position ouverte, dans les limites du cœur.
- Images contrôlées à quatre moments du battement, homme et femme, avec et sans coupe.

Limites : valves reconstituées, non validées médicalement. Pas d'essai sur Quest ni sur PC avec carte graphique.
