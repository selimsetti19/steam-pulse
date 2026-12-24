# Notes pour la présentation

## Données
- Steam Reviews (Kaggle): environ 6,4 M d'avis en anglais.
- Échantillon reproductible de 40 000 avis (random_state=42), textes tronqués à 300 caractères.
- Nettoyage: 38 759 avis gardés. Les avis courts sont conservés volontairement.

## Un calcul
- TF-IDF transforme le texte en nombres, la régression logistique prédit la probabilité qu'un avis soit positif.
- "Decision to investigate": parmi le quart des jeux avec le plus d'avis, celui qui a le plus faible % d'avis positifs.

## Un choix de conception
- Un fichier par rôle (data_loader, model, game_explorer, analyzer), pour tester et expliquer chaque partie séparément.
