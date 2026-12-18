# V8 — Vérifications locales
- Base intégrale reconstruite à partir des archives V1 à V7 ; 310 fiches et 269 GLB inchangés.
- Godot 4.8 : import headless réussi sans erreur de script, puis test res://tests/smoke.gd : TESTS_OK (672 vérifications).
- V8 : ajout, relecture locale et retrait persistant des favoris ; filtre. Quiz régional, questions uniques, quatre choix distincts, maillages anatomiques sourcés, modèle isolé sans réponse visible, score et refus du double comptage, retour à la sélection/région/caméra.
- Les vérifications V7 sont conservées dont acceptation des maillages, sélection et scène VR créée sans casque.
- Les binaires ne sont pas inclus ; la CI Godot 4.4.1 et les tests physiques Windows, Android et Quest restent à confirmer. Les tests sont automatisés en mode headless, aucune validation graphique visuelle ni validation médicale n'est revendiquée.
