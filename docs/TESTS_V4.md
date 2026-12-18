# V4 — Vérifications locales
- Godot 4.8 : import sans erreur des 98 GLB, test headless `TESTS_OK`.
- Catalogue : 259 identifiants, 206 os, références et liens vers les maillages cohérents.
- Vérification des limites de chaque maillage importé contre le manifeste ; sélection par collision du fémur, filtre des maillages, recherche par FMA, cadrage et distinction des morphologies.
- Contrôle visuel interne du squelette importé dans Blender : axes, orientation et alignement global cohérents ; mains et pieds manquent encore dans cet ensemble de maillages.
- Maillages : 209 719 triangles répartis sur 98 GLB. Les performances n'ont pas été mesurées sur téléphone ou Quest.
- Export : la CI utilise Godot 4.4.1. Les quatre exports V4 restent à vérifier sur GitHub Actions et les appareils finaux.
- Limites : aucune validation médicale, pas de test de rendu de l'interface sur appareil, pas de mesure de FPS, de mémoire ou de confort VR, mannequin féminin et structures non importées encore schématiques.
