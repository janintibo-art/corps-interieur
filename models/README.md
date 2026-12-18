# Maillages anatomiques — V7

Le moteur propose un point d'intégration : un fichier `models/<identifiant>.glb` (par exemple `models/heart.glb`) remplace les primitives de la fiche associée. Un fichier `models/male/<identifiant>.glb` ou `models/female/<identifiant>.glb` a priorité pour cette morphologie.

Contrat : glTF 2.0 binaire, géométrie dans le repère du corps (mètres, Y vers le haut, Z antérieur, X positif vers la gauche du sujet vu de face), origine du modèle à la plante des pieds, corps de référence d'environ 1,8 m. Un maillage distinct par structure, avec un identifiant persistant. Les sous-maillages récupèrent la couleur de leur système et une collision de sélection triangulée. Le cadrage V7 utilise les limites 3D des maillages importés.

La V7 contient 269 GLB issus de BodyParts3D 3.0, placés uniquement dans `models/male/`. Parmi ces modèles figurent 198 os, dont les 106 os des mains et pieds, et 71 maillages non osseux. Les poumons, le grêle, l’aorte et le thymus sont assemblés à partir de plusieurs composants de la source ; une fiche signale l’étendue connue ou partielle des modèles. La V7 ajoute des sous-structures cardiaques et cérébrales ; les coronaires et les muscles papillaires sont assemblés à partir des fragments documentés. Les valves mitrale, tricuspide et pulmonaire sont sourcées ; la valve aortique, les cavités cardiaques et les enveloppes générales du cœur et de l’encéphale restent schématiques. Les fichiers sont convertis depuis les STL d'un miroir épinglé (identifiants FMA contrôlés). Voir `LICENSE_BODY_PARTS_3D.txt`, `data/bodyparts3d_manifest.json` et `scripts/import_bodyparts3d.py`. Les maillages dérivés restent sous CC BY-SA 2.1 Japan.

Les autres structures et le mannequin féminin sont encore des approximations inventées. Le filtre « Maillages anatomiques seuls » permet d'écarter les formes schématiques. Les limites des maillages importés ont été vérifiées par rapport au manifeste, mais la fidélité morphologique n'a pas été validée par un professionnel. Les maillages importés sont normalisés ensemble, sans garantir une échelle clinique individuelle.

Ne pas importer de modèles sans vérifier la licence, la qualité, les côtés, l'échelle et les droits de redistribution. Une source féminine distincte reste à trouver. Voir docs/ROADMAP.md.

La conversion incrémentale accepte `--only-new` pour conserver les exports des versions précédentes validés.
