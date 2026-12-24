# Dictionnaire des données

Source: Steam Reviews (Kaggle, andrewmvd/steam-reviews).

| Colonne | Description |
|---|---|
| app_id | identifiant du jeu sur Steam |
| app_name | nom du jeu |
| review_text | texte de l'avis (tronqué à 300 caractères dans l'échantillon) |
| review_score | 1 = avis positif (recommandé), -1 = avis négatif |
| review_votes | 1 = l'avis a été jugé utile, 0 sinon |
| text_len | longueur d'origine de l'avis en caractères (ajoutée par make_sample.py) |
| positive | 1 si review_score = 1, sinon 0 (colonne calculée) |
| helpful | 1 si review_votes > 0, sinon 0 (colonne calculée) |
