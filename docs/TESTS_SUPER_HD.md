# Contrôles Super HD — 25/12/2026

Windows 11, RTX 4070, Godot 4.4.1, fenêtre 2560×1440, sans synchronisation verticale.

| Vue | Triangles affichés | Images/s |
|---|---:|---:|
| Tous les muscles | 9,8 M | 201 |
| Peau | 0,45 M | 387 |
| Squelette | 1,7 M | 434 |
| Encéphale, surface | 0,84 M | 400 |
| Visage, muscles | 0,57 M | 372 |

- Premier affichage de tous les muscles : environ 0,4 s, fichiers déjà en cache disque.
- Clic, sélection, isolement, coupe, retour en Haute, passage à la femme et retour : vérifiés sur GPU (`tests/super_capture.gd`).
- Tests existants et validations des maillages : réussis. Pack Android et Windows VR : aucun fichier Super HD.
- Non testé : exécutable Windows final (seul son pack l'a été), autres cartes graphiques, vrai téléphone.
- Corps féminin : maillages denses vérifiés de la même façon, ainsi que le passage homme ↔ femme.
