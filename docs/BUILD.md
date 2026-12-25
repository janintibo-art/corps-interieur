# Compilations Windows, Android, Windows VR et Quest

## GitHub Actions (recommandé depuis Termux)

Cette archive a le projet directement à sa racine. Décompresser dans un nouveau dossier, vérifier la présence du répertoire caché .github, puis pousser dans un nouveau dépôt GitHub. Les quatre jobs de compilation sont indépendants ; le vert de l'un ne garantit pas les autres.

Exemple : si le ZIP est dans Téléchargements sur Android :

```bash
pkg install git gh unzip -y
termux-setup-storage
mkdir -p ~/corps-interieur-v1
unzip ~/storage/downloads/corps_interieur_v1.zip -d ~/corps-interieur-v1
cd ~/corps-interieur-v1
git init -b main
git add .
git commit -m "Corps Interieur V1"
gh auth status || gh auth login
gh repo create corps-interieur --private --source=. --remote=origin --push
```

Ne pas lancer la création si le dépôt existe déjà : ajouter l'URL de ce dépôt comme remote origin, puis pousser après avoir vérifié son contenu. Le dépôt privé est proposé par défaut ; rendre public uniquement si vous le souhaitez. Si Git refuse le commit faute d'identité, configurer git user.name et user.email.

Ouvrir Actions sur le dépôt, attendre la fin des 4 jobs puis télécharger les artefacts correspondants. GitHub compresse les artefacts dans un ZIP contenant l'EXE ou l'APK. Ne pas confondre le ZIP source et les binaires générés.

| Job | Fichier prévu |
|---|---|
| windows | CorpsInterieur.exe |
| android | CorpsInterieur.apk |
| windows-vr | CorpsInterieurVR.exe |
| quest | CorpsInterieurVR.apk |

Les APK sont des exports *debug* signés pour essais, pas des versions de magasin. Si aucun secret de signature stable n'est configuré, le workflow crée une clé de développement lors de chaque job : une mise à jour Android peut nécessiter la désinstallation de l'ancienne version. Désinstaller supprime aussi les favoris. Pour les versions suivantes, configurer le secret GitHub ANDROID_DEBUG_KEYSTORE_BASE64 avec le même keystore de développement (alias androiddebugkey, mot de passe android). Une publication nécessitera une véritable clé release distincte non stockée dans les sources.

L'environnement de création de ce ZIP n'avait ni modèles d'export Windows/Android ni SDK Android. Les quatre jobs n'ont donc pas été exécutés à distance : des ajustements CI restent possibles. Le plugin OpenXR Vendors n'est pas inclus dans le ZIP ; le job Quest le récupère à la version indiquée.

## Exporter dans Godot sur PC
Installer les modèles d'export 4.4.1 via Éditeur > Gérer les modèles d'export. Le projet comprend les 4 préréglages.
- Windows Desktop / Windows VR : choisir Exporter le projet, dossier build correspondant. Le PCK est intégré dans l'exe.
- Android : installer Java 17 et SDK Android conformément à la documentation Godot 4.4, renseigner les chemins dans les paramètres de l'éditeur et exporter en debug.
- Quest : installer OpenXR Vendors compatible Godot 4.4 (workflow : 4.2.2-stable). Le plugin doit être à res://addons/godotopenxrvendors. Ouvrir le projet, installer le modèle de build Android, vérifier que le préréglage Meta Quest utilise Gradle, XR Mode OpenXR, plugin Meta activé et architecture arm64-v8a. Exporter un APK debug. Le Quest doit être en mode développeur pour une installation de test par ADB ; utiliser la procédure Meta adaptée au casque. 
- Windows VR : activer le runtime OpenXR du casque et connecter le Quest 3 au PC par Link/Air Link avant de lancer CorpsInterieurVR.exe. Pas de mode VR testé avec le casque dans cette livraison.

## Vérifications d'acceptation futures (sur matériel)
1. Android : démarrage, sélection tactile, rotation, boutons et lisibilité ; aucune permission inutile.
2. Windows : rotation 360°, catalogue, clic sur un os sélectionnable, zoom, stabilité.
3. Quest 3 autonome : démarrage immersif stéréoscopique, tracking, rayons des deux contrôleurs, déclenchement de chaque bouton, texte lisible, absence d'inconfort.
4. PCVR : vérifier détection OpenXR, retour écran sans casque et fonctionnement Link/Air Link. Contrôler stabilité et fréquence d'affichage.
5. Pour chaque APK, vérifier signature et installation ; réviser la CI si une dépendance d'export change.

## Références techniques
- https://docs.godotengine.org/en/4.4/tutorials/export/exporting_for_android.html
- https://docs.godotengine.org/en/4.3/tutorials/xr/deploying_to_android.html
- https://godotvr.github.io/godot_openxr_vendors/getting-started/downloading.html
- https://github.com/GodotVR/godot_openxr_vendors/releases/tag/4.2.2-stable
