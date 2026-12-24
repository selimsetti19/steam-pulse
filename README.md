# 🎮 SteamPulse

Application Streamlit qui analyse les avis des joueurs Steam.

- **Game Explorer (BI)**: quels jeux ont beaucoup d'avis mais peu d'avis positifs, et de quoi les joueurs se plaignent.
- **Review Analyzer (ML)**: prédiction positif/négatif d'un avis (TF-IDF + régression logistique), avec explication par mots.
- **Données & définitions**: contrôles qualité et définition de chaque indicateur.

## Dataset
Steam Reviews (Kaggle, environ 6,4 M d'avis en anglais). Le dépôt contient un échantillon
reproductible de 40 000 avis (`reviews_sample.csv`, random_state=42, textes tronqués à 300 caractères).

## Lancer
1. Télécharger le projet (Code > Download ZIP) et le décompresser
2. `pip install -r requirements.txt`
3. `streamlit run app.py`

## Régénérer l'échantillon (optionnel)
Mettre le CSV complet dans `data/` puis lancer `python make_sample.py`.

## Auteur
selim
