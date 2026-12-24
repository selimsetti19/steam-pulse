# Modèle de prédiction

Objectif: prédire si un avis Steam est positif (recommandé) ou négatif.

- **TF-IDF**: transforme chaque avis en nombres. Un mot compte plus s'il est fréquent
  dans l'avis mais rare dans l'ensemble des avis.
- **Régression logistique**: calcule la probabilité que l'avis soit positif à partir de ces nombres.
- **Séparation 80 % / 20 %**: le modèle apprend sur 80 % des avis et est évalué sur 20 % qu'il n'a jamais vus.
- **class_weight="balanced"**: les avis positifs sont plus nombreux, on rééquilibre pour ne pas ignorer les négatifs.
- **Métriques**: accuracy (part de bonnes prédictions) et F1 macro (moyenne du F1 des deux classes).
  Les valeurs sont affichées dans l'onglet Review Analyzer.
