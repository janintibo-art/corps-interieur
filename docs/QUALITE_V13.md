# Qualité graphique et zoom V13

## PC (mode écran)
Dans la barre sous le modèle 3D, choisir la qualité. Les changements prennent effet immédiatement, sans réinitialiser l'anatomie.
| Profil | Résolution du viewport 3D | MSAA demandé | Ombres directionnelles | Usage |
|---|---|---|---|---|
| Éco | 50 % par axe | désactivé | non | ordinateur modeste |
| Équilibrée | native | 2× | non | utilisation courante |
| Haute (défaut PC) | native | 4× | oui | PC performant |
| Ultra | native | 8× | oui | essai de qualité maximale |

Les réglages changent aussi la lumière principale, la lumière d'appoint et l'éclairage ambiant. L'anticrénelage est demandé au moteur ; la prise en charge effective dépend du GPU et du pilote. Le mode Ultra ne change pas la géométrie des maillages.

## Téléphone
Aucun réglage nécessaire : profil automatique, plafond de 60 images/s ; départ Équilibrée, baisse vers Éco après trois échantillons successifs inférieurs à 43 FPS (un toutes les deux secondes), retour à Équilibrée après huit échantillons à 57 FPS ou plus. La zone intermédiaire évite les changements incessants. Sans ombres dynamiques. Il s’agit d'une adaptation empirique, pas d'une mesure thermique ; aucun téléphone réel n'a encore été mesuré.

## VR
Le bouton Qualité 3D cycle les profils. En PCVR les quatre profils sont disponibles, avec le niveau Équilibrée par défaut ; en Quest autonome trois profils (Éco, Équilibrée, Haute), aucune ombre dynamique et plafond 4× MSAA. Les buffers de rendu des yeux gardent la résolution du runtime OpenXR. Les FPS affichés sont ceux rapportés par le moteur, pas les mesures de reprojection du compositeur. Les préférences PC, PCVR et Quest sont enregistrées séparément dans user://graphics_v13.cfg.

## Zoom
- PC : glisser pour tourner, molette / curseur / boutons − et + pour agrandir ou reculer, clic droit ou milieu glissé pour déplacer le cadrage. Zoom sur la fiche pour centrer la structure. 100 % revient à la distance initiale du dernier cadrage.
- Téléphone : pincer/écarter deux doigts pour zoomer, déplacer deux doigts pour cadrer ; un doigt pour tourner et toucher pour sélectionner.
- VR : « Zoom / retour » isole et cadre la structure sélectionnée. « Zoom + », « Zoom − » et « Zoom 100 % » ajustent l'échelle autour du point étudié, entre 50 % et 200 % du cadrage initial ; la rotation préserve le point étudié. Pas de déplacement artificiel de la caméra.

## Protocole comparatif à effectuer sur les appareils
1. Windows RTX 4070 : tester chaque profil avec le corps entier en muscles, puis un pied et le cou ; tourner et découper pendant 30 secondes. Relever FPS stables, netteté et qualité des ombres ; essayer Ultra.
2. Quest 3 autonome : commencer Équilibrée, tester Éco et Haute séparément. Comparer les FPS à la fréquence du casque et utiliser les métriques OpenXR/Quest si disponibles ; arrêter en cas d'inconfort, saccades ou chauffe excessive. Tester zoom, rotation et sélection fine.
3. PCVR Quest 3 via Link/Air Link : partir Équilibrée, puis Haute et Ultra si la fluidité reste stable. Relever les FPS, la fréquence, les éventuelles images reprojetées et la lisibilité des fiches.
4. Samsung : mode automatique, tourner le modèle complet, puis pincer pour zoomer sur la main. Observer si le profil baisse et remonte, si le texte reste lisible et si la sélection fonctionne. Vérifier la chaleur et l'autonomie après quelques minutes.
5. Pour chaque anomalie, indiquer appareil, profil, région et action, avec une capture ou vidéo si possible.

Les réglages ne fournissent ni mesure médicale ni garantie de performances matérielles. Ils sont testés logiquement sous Godot 4.8 headless ; les GPU, les gestes physiques et le casque restent à tester.
