import streamlit as st


def render():
    st.subheader("📖 Définitions")
    st.markdown("""
- **Avis positif**: `review_score = 1` (le joueur recommande le jeu). `-1` = non recommandé.
- **% positifs**: avis positifs / total des avis (d'un jeu ou global).
- **Avis utile**: `review_votes > 0` (au moins un joueur l'a jugé utile).
- **Jeu analysé**: jeu avec au moins `MIN_REVIEWS_PER_GAME` avis dans l'échantillon.
- **Decision to investigate**: parmi le quart des jeux avec le plus d'avis, ceux qui ont le plus faible % positifs. Une association n'établit pas une cause.
- **Mots d'un jeu**: poids TF-IDF moyen des mots dans ses avis négatifs (ou positifs).
- **Modèle**: TF-IDF (importance des mots) + régression logistique. Accuracy = part de bonnes prédictions; F1 macro = moyenne du F1 des deux classes (utile car les avis positifs sont majoritaires).
""")
