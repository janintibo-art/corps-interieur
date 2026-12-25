# Super HD (PC, mode écran)

Cinquième niveau de « Qualité 3D », réservé à l'export *Windows Desktop*. Il est choisi par défaut avec une carte graphique dédiée ; les quatre autres niveaux restent disponibles. Téléphone, Quest et Windows VR ne changent pas : ni moteur de rendu, ni maillages supplémentaires.

- **Maillages** : 671 pièces, 15,2 millions de triangles (2,0 millions en standard), 131 Mo dans `models/super/*.chd`. Mêmes STL sources vérifiés par SHA-256, réduits seulement au-delà d'environ 70 000 triangles par pièce. Chargement en arrière-plan ; le maillage standard reste affiché en attendant et sert toujours aux clics.
- **Rendu** : Forward+ (feature `hd`), vue 3D à la résolution réelle de l'écran avec suréchantillonnage, ombres douces, ombrage de contact, lumière de studio qui suit la caméra.
- **Matières** : une par type de tissu. Le fin grain de surface est un bruit décoratif, pas un détail anatomique ; les stries des muscles viennent de la source.
- **Limites** : modèle masculin uniquement pour les maillages denses ; le corps féminin profite du rendu, pas encore de la finesse. Aucune validation médicale.

## Reconstruire les maillages
```
blender -b --python scripts/build_super_meshes.py -- <dossier des STL> .
python scripts/build_super_meshes.py --manifest .
python scripts/validate_super_assets.py
```
## Contrôle sur un vrai GPU
```
godot --path . --rendering-method forward_plus --resolution 2560x1440 --script res://tests/super_capture.gd -- <dossier de sortie>
```
Mesuré le 25/12/2026 sur RTX 4070, fenêtre 2560×1440, sans synchronisation verticale : voir `docs/TESTS_SUPER_HD.md`.
