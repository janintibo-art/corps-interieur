# Import des futurs vrais maillages anatomiques

Le moteur V1 propose un point d'intégration : un fichier `models/<identifiant>.glb` (par exemple `models/heart.glb`) remplace les primitives de la fiche associée. Un fichier `models/male/<identifiant>.glb` ou `models/female/<identifiant>.glb` a priorité pour cette morphologie.

Contrat : glTF 2.0 binaire, géométrie dans le repère du corps (mètres, Y vers le haut, Z antérieur, X positif vers la gauche du sujet vu de face), origine du modèle à la plante des pieds, corps de référence d'environ 1,8 m. Un maillage distinct par structure, avec un identifiant persistant. Les sous-maillages récupèrent la couleur de leur système et une collision de sélection triangulée. La géométrie importée nécessite encore une vérification des limites utilisées par la caméra (V1 : cadrage calculé à partir du schéma).

Il n'y a **aucun maillage médical** dans cette archive. Les primitives sont des approximations inventées pour tester l'application et ne doivent pas être utilisées pour apprendre une morphologie exacte. Ne pas importer de modèles sans vérifier la licence, la qualité, les côtés, l'échelle et les droits de redistribution.

Candidats à étudier : BodyParts3D et Z-Anatomy. Le projet reste autonome ; il ne reprend pas l'interface ni le code d'un atlas existant. Voir docs/ROADMAP.md.
