# Références et provenance

Les textes français du catalogue sont des textes de départ originaux, non relus médicalement. Les liens web dans chaque fiche sont destinés à la vérification et à l'approfondissement, pas à une affirmation de validation de la fiche.

Principales sources de faits et pistes de lecture :
- OpenStax, Anatomy and Physiology 2e, https://openstax.org/books/anatomy-and-physiology-2e/pages/1-2-structural-organization-of-the-human-body
- Squelette axial / appendiculaire : https://openstax.org/books/anatomy-and-physiology-2e/pages/7-1-divisions-of-the-skeletal-system
- Crâne : https://openstax.org/books/anatomy-and-physiology-2e/pages/7-2-the-skull
- Membres : https://openstax.org/books/anatomy-and-physiology-2e/pages/8-chapter-review
- Cœur, poumons, reins, foie : chapitres 19, 22, 25, 23 du même ouvrage.
- Licence OpenStax A&P 2e : CC BY-NC-SA 4.0 ; pas de reproduction des figures ou du manuel dans ce projet. Toute adaptation substantielle ou import futur doit respecter la licence et les crédits, et la contrainte non commerciale doit être examinée avant redistribution.

## Maillages V7
- BodyParts3D 3.0 (20110915), adulte masculin : https://dbarchive.biosciencedbc.jp/en/bodyparts3d/desc.html
- Licence officielle actuelle : https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html
- Miroir utilisé et épinglé : https://github.com/Kevin-Mattheus-Moerman/BodyParts3D/tree/2c83c698788cff57f6317bddcf712e7acfbea7d8
- Les STL dérivés du miroir sont sous CC BY-SA 2.1 Japan, licence conservée pour leurs GLB. Crédits complets dans `models/LICENSE_BODY_PARTS_3D.txt`.
- Traçabilité par FMA, empreinte SHA-256, limites et nombre de triangles dans `data/bodyparts3d_manifest.json`.
- Les formes primitives restantes ne sont pas des maillages anatomiques sourcés. La morphologie féminine reste schématique.

## Approfondissement V7
- Cœur, valves, cavités et coronaires : https://openstax.org/books/anatomy-and-physiology-2e/pages/19-1-heart-anatomy
- Encéphale, régions corticales et sous-corticales : https://openstax.org/books/anatomy-and-physiology-2e/pages/13-2-the-central-nervous-system
- Les correspondances des primitives V7 ont été vérifiées dans les métadonnées `parts_list_e.txt` et `composite_parts.txt` du miroir BodyParts3D 3.0, au commit épinglé ci-dessus. Les 30 STL utilisés pour les 19 nouveaux GLB ont été contrôlés par leur taille et SHA Git avant conversion. Le manifeste conserve les SHA-256 des STL et les limites des exports.
- Les termes et descriptions françaises sont des introductions originales et les liens constituent des pistes de vérification. Pas de reproduction des figures ou du manuel.


## Enrichissement V10
- Données : même version BodyParts3D 3.0 et même miroir épinglé que les versions précédentes. Les FMA et les noms anglais des 51 STL sont repris des métadonnées du miroir ; la taille et l'empreinte Git ont été vérifiées par rapport à son arbre Git. Voir `data/bodyparts3d_v10_sources.json`.
- Licence du miroir : https://github.com/Kevin-Mattheus-Moerman/BodyParts3D/blob/2c83c698788cff57f6317bddcf712e7acfbea7d8/LICENSE_content
- Notice officielle de 2026 sur la licence CC BY 4.0 des données directes : https://dbarchive.biosciencedbc.jp/update_histories/180. Pour les STL dérivés de ce miroir, la redistribution de la présente version conserve la licence annoncée par le miroir CC BY-SA 2.1 Japan.
- Muscles axiaux : https://openstax.org/books/anatomy-and-physiology-2e/pages/11-chapter-review
- Ceinture scapulaire et membres supérieurs : https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs
- Ceinture pelvienne et membres inférieurs : https://openstax.org/books/anatomy-and-physiology-2e/pages/11-6-appendicular-muscles-of-the-pelvic-girdle-and-lower-limbs
- Les descriptions françaises sont des introductions originales à vérifier ; les illustrations de ces ouvrages n'ont pas été réutilisées.


## Enrichissement musculaire V11
- 86 STL du même miroir BodyParts3D 3.0 ; correspondances des noms anglais et FMA/BP, tailles, SHA Git et SHA-256 : `data/bodyparts3d_v11_sources.json`. Les identifiants BP des chefs de l'extenseur ulnaire du carpe correspondent aux métadonnées du miroir, pas à des codes FMA inventés.
- Références pédagogiques générales : OpenStax Anatomy and Physiology 2e, chapitre 11.5 : https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs
- Muscles intrinsèques de la main : https://teachmeanatomy.info/fr/membre-superieur/muscles/main/
- Les descriptions françaises sont originales et introductives, non validées médicalement. Aucune figure de ces sources textuelles n'est réutilisée.

## Approfondissement V12 — membres inférieurs
- OpenStax, Anatomy and Physiology 2e, musculature des membres inférieurs : https://openstax.org/books/anatomy-and-physiology-2e/pages/11-6-appendicular-muscles-of-the-pelvic-girdle-and-lower-limbs
- TeachMeAnatomy, muscles de la région glutéale et du pied : https://teachmeanatomy.info/lower-limb/muscles/gluteal-region/ et https://teachmeanatomy.info/lower-limb/muscles/foot/
- Textes français introductifs originaux, liens pour approfondissement ; pas de reproduction des figures ou du manuel.
- 96 STL du miroir BodyParts3D 3.0 au commit épinglé, contrôlés par taille, Git SHA et SHA-256 avant conversion en 92 GLB. Journal `data/bodyparts3d_v12_sources.json`, empreintes, FMA et triangles exportés dans le manifeste global.

## V13 — muscles axiaux et réglages graphiques
- OpenStax Anatomy and Physiology 2e, sections 11.3, 11.4 et 11.5 : https://openstax.org/books/anatomy-and-physiology-2e/pages/11-3-axial-muscles-of-the-head-neck-and-back ; https://openstax.org/books/anatomy-and-physiology-2e/pages/11-4-axial-muscles-of-the-abdominal-wall-and-thorax ; https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs
- TeachMeAnatomy : https://teachmeanatomy.info/back/muscles/intrinsic/ et https://teachmeanatomy.info/neck/muscles/prevertebral/. Descriptions françaises introductives originales, non validées médicalement.
- 48 STL du miroir BodyParts3D 3.0 épinglé, vérifiés par taille, SHA Git et SHA-256 ; journal `data/bodyparts3d_v13_sources.json`.
- API graphiques Godot 4.4 : https://docs.godotengine.org/en/4.4/classes/class_viewport.html et https://docs.godotengine.org/en/4.4/classes/class_openxrinterface.html.

## V14 — tête, cou et variantes HD
- OpenStax Anatomy and Physiology 2e, chapitre 11.3 : https://openstax.org/books/anatomy-and-physiology-2e/pages/11-3-axial-muscles-of-the-head-neck-and-back
- TeachMeAnatomy, muscles d'expression faciale : https://teachmeanatomy.info/head/muscles/facial-expression/ ; cou : https://teachmeanatomy.info/neck/muscles/scalene/ , https://teachmeanatomy.info/neck/muscles/infrahyoid/ et https://teachmeanatomy.info/neck/muscles/suprahyoid-muscles/
- 69 STL sources du miroir BodyParts3D 3.0 épinglé, vérifiés par taille, SHA Git et SHA-256 ; journal `data/bodyparts3d_v14_sources.json`. Les variantes HD utilisent exactement les mêmes empreintes de STL que les maillages standard : `data/bodyparts3d_hd_manifest.json`; objectifs de réduction par composant dans `data/bodyparts3d_hd_plan.json`.
- Textes français introductifs originaux, non validés médicalement. Aucune figure des références textuelles n'est reproduite.

## V34 — fiches complétées
- OpenStax Anatomy and Physiology 2e, sections 19.1, 21.1, 22.1, 23.5, 23.6, 25.3 et 27.1, et section 25.4 de la première édition : volumes, tailles et fonctionnement.
- StatPearls (NCBI Bookshelf) : larynx NBK538202, bronches et segments NBK470197, système porte NBK554589. InformedHealth.org : œil NBK279248.
- Foie, veines hépatiques et volume à conserver : https://pmc.ncbi.nlm.nih.gov/articles/PMC7944681/ ; zones de la prostate : https://pmc.ncbi.nlm.nih.gov/articles/PMC4160650/
- National Eye Institute : décollement de la rétine, dégénérescence maculaire, cataracte. NIDDK : reins, calculs, pancréatite. NIDCD : voix rauque.
- Les faits d'anatomie générale absents de ces pages (tailles des conduits, muscles de l'œil, repères de voisinage) viennent des connaissances usuelles des manuels et n'ont pas été revérifiés un par un. Textes français originaux, non validés médicalement.

## V35 — fiches complétées
- OpenStax Anatomy and Physiology 2e, sections 13.2, 13.3 et 27.2 ; StatPearls, moelle épinière : NBK545206.
- NINDS : Know Your Brain, AVC, maladie de Parkinson. MedlinePlus : grossesse extra-utérine.
- Niveaux des lésions de la moelle : https://pmc.ncbi.nlm.nih.gov/articles/PMC4303793/
- Dépistages organisés en France (sein, col de l'utérus, côlon) : https://www.sante.fr/node/6706905
- Les autres faits d'anatomie générale viennent des connaissances usuelles des manuels et n'ont pas été revérifiés un par un. Textes français originaux, non validés médicalement.

## V36 — valves du cœur reconstituées
- Les valves mitrale, tricuspide, pulmonaire et aortique affichées sont des dessins pédagogiques de l'application, pas des maillages d'atlas. Licence CC BY-SA 2.1 JP, comme BodyParts3D dont elles suivent le cœur.
- Mesuré dans BodyParts3D 3.0 : contour des passages entre atriums et ventricules, place de la valve pulmonaire (FMA7246 et pièces voisines du cœur), pointes des muscles papillaires. Place et rayon de la valve aortique : atlas HuBMAP v1.5 masculin et féminin (CC BY 4.0).
- Reconstitué : forme fermée et ouverte des feuillets, épaisseur, cordages, moment d'ouverture. Le nombre de feuillets et l'ordre du cycle cardiaque suivent OpenStax Anatomy and Physiology 2e, sections 19.1 et 19.3.

## V37 — toutes les fiches complétées
- OpenStax Anatomy and Physiology 2e, sections 19.4, 23.4, 23.6 et 25.3 : cœur, estomac, foie, vésicule biliaire, pancréas et reins.
- ameli.fr : infarctus, fracture du col du fémur, entorse du genou. Santé.fr : règle ABCDE du mélanome. HAS : dépistage de l'anévrisme de l'aorte abdominale.
- StatPearls : fractures des côtes (NBK541020), hernies discales, absence de rate. AMBOSS : fracture du scaphoïde. MedlinePlus : dent définitive tombée, âges de sortie des dents.
- Absence du long palmaire : https://pmc.ncbi.nlm.nih.gov/articles/PMC7292683
- Les autres faits d'anatomie générale et conseils courants viennent des connaissances usuelles des manuels et n'ont pas été revérifiés un par un. Textes français originaux, non validés médicalement.
