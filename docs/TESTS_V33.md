# V33 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V33 : lancement et arrêt sur l'écran et en VR, rôle de chaque pièce, oreillettes contractées avant les ventricules, 70 battements par minute, animation pendant une coupe, retour aux matières habituelles à l'arrêt, corps féminin.
- `tests/ui_phone_v15.gd` : PHONE_OK, avec l'animation et la coupe ouvertes ensemble. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v33_motion.py` : repères du mouvement contrôlés sur les deux corps.
- Coût mesuré avec un rendu logiciel, sans carte graphique : une image animée coûte autant qu'une image du modèle qu'on fait tourner (écart de -11 % à -2 % sur 4 vues), et le script 0,001 ms par image. À l'arrêt, le téléphone ne redessine toujours rien.
- Matières Super HD : les shaders compilent et bougent avec le moteur de compatibilité. Pas d'essai avec Forward+, faute de carte graphique ici.

Limites : mouvement simplifié et un peu amplifié (diaphragme 18 mm, sternum 13 mm vers l'avant, au repos). Les valves ne s'ouvrent pas. La sélection au doigt vise la position de repos, à quelques millimètres près. Pas de validation médicale.
À contrôler sur matériel : fluidité et batterie du téléphone pendant l'animation, Quest, Super HD sur PC.
