# Comparer la qualité graphique — V14

Le mode Ultra PC/PCVR active les variantes HD disponibles sans modifier l'organisation pédagogique de l'atlas. Les 22 variantes sont des maillages réellement plus denses, issus de la même source anatomique ; les 537 autres structures 3D sourcées restent en qualité standard.

Exemples (nombre de triangles exportés) :

| Structure | Standard | HD |
|---|---:|---:|
| Peau | 31 563 | 124 637 |
| Paroi cardiaque (et non cœur entier) | 8 008 | 30 012 |
| Scapula droite | 2 600 | 11 000 |
| Trapèze droit, 3 portions | 17 961 | 53 965 |
| Masséter droit, deux portions | 7 998 | 22 088 |
| Temporal droit | 3 963 | 15 962 |
| Orbiculaire de l'œil droit | 6 000 | 16 000 |
| Abducteur de l'hallux droit | 1 998 | 7 499 |

## Test PC RTX 4070
1. Ouvrir le logiciel, afficher la peau, choisir Haute puis Ultra. Comparer les contours en zoomant ; la ligne qualité indique le nombre de variantes HD actives.
2. Choisir Muscles · mastication, sélectionner et isoler le masséter droit. Dans sa fiche, la mention « HD actif » et le nombre de triangles confirment la variante.
3. Passer de Haute à Ultra tout en gardant la sélection et une coupe ; comparer les détails et les FPS.
4. Afficher Muscles · tête, puis Muscles · expression du visage. Passer à une région sans HD et observer le compteur qui doit baisser, puis revenir à Haute.
5. Pour la fluidité réelle : tourner, zoomer et découper pendant 30 secondes ; noter le profil, les FPS stables, les éventuels ralentissements lors du premier chargement et les problèmes visuels.

## Autres appareils
- PCVR : commencer Équilibrée, essayer Haute puis Ultra si la fluidité reste stable. Les variantes HD se chargent à la demande en Ultra. Vérifier la lisibilité et la reprojection avec les outils du casque ; les FPS dans l'application sont indicatifs.
- Quest 3 autonome et téléphone : les nouvelles structures standard sont présentes, mais les maillages HD ne sont pas embarqués. La qualité et le zoom V13 sont conservés. Comparer les profils disponibles, la sélection tactile et la fluidité.
- La sélection et le plan de coupe s'appliquent au maillage actif ; revenir de Ultra à Haute ne modifie pas le système, la région, la structure sélectionnée ni l'isolation.
- Les préférences précédentes sont conservées dans user://graphics_v13.cfg.

Aucune précision clinique n'est garantie. Le niveau HD reste partiel. Les tests GPU et matériels sont encore à effectuer.
