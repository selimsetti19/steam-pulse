# Nettoyage des données

Échantillon aléatoire de 40 000 avis (random_state=42), textes tronqués à 300 caractères.
Après nettoyage: 38 759 avis (environ 3 % retirés).

- Avis sans nom de jeu ou sans texte: supprimés (inutilisables).
- Textes vides: supprimés.
- Doublons: seulement pour les textes de 30 caractères ou plus (copier-coller, spam).
  Les avis courts comme "good" ou "10/10" sont gardés: ce sont des avis légitimes.
- review_score: seules les valeurs -1 et 1 sont gardées.
