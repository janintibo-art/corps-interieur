# V6 — Vérifications locales
- 250 GLB sourcés, 482 886 triangles, 198 os et 52 autres structures. 39 nouveaux GLB (assemblage de plusieurs pièces sources pour les poumons, le grêle, le thymus et l'aorte). Les 211 GLB précédents sont conservés sans réécriture.
- 286 fiches, 198 enrichies, 60 avec des liens anatomiques réciproques. Les liens ne sont proposés que si leur cible est disponible dans la morphologie et le mode de provenance actifs.
- Import Godot 4.8, tests headless : TESTS_OK. Vérification des limites de tous les modèles, recherche, sélection, régions osseuses et viscérales, liens entre systèmes, isolement, changement de morphologie, couleurs pédagogiques, navigation VR sans casque.
- Contrôle visuel interne des maillages sources des organes dans Blender (face/dos) : orientation et alignement global cohérents. La scène de contrôle n'est pas une capture de l'application.
- Le cœur complet, l'encéphale complet, huit os et les autres éléments non importés restent schématiques ; les vaisseaux sources peuvent être partiels et les cavités ventriculaires sont des volumes pédagogiques. Le maillage féminin complet et la relecture médicale restent à effectuer.
- CI Godot 4.4.1 inchangée hors nom des artefacts. Les quatre compilations V6 et les performances réelles sur les appareils ne sont pas encore vérifiées.
