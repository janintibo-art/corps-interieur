# V20 — Vérifications locales
Godot 4.4.1 sous Linux, la version utilisée par la compilation GitHub.

- `tests/smoke.gd` : TESTS_OK. Contrôles V20 : 790 fiches, régions des deux genoux, sources et attributions HuBMAP, ligament large masqué par défaut.
- `tests/ui_phone_v15.gd` : PHONE_OK. `tests/ui_layout_v13.gd` : LAYOUT_OK.
- `scripts/validate_v20_assets.py` : 43 GLB, 59 464 triangles, aucun de surface nulle ; côtés, ménisques sur le plateau tibial, médial en dedans du latéral.
- Recalage du genou : écart médian de 0,7 à 1,8 mm entre les os des atlas et ceux de l'application. Après correction, aucun sommet de ligament ou de ménisque n'est dans un os (mesure approchée, sur points échantillonnés).

Limites : le quadriceps de BodyParts3D descend déjà jusqu'au tibia et recouvre en partie le ligament patellaire. La mise en place est approchée et n'a pas de validation médicale.
À contrôler sur matériel : fluidité sur téléphone et Quest.
