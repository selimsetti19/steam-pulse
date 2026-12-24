import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from config import RANDOM_STATE


def train_model(df):
    """TF-IDF + régression logistique : prédit si un avis est positif (1) ou négatif (0)."""
    X_train, X_test, y_train, y_test = train_test_split(
        df["review_text"], df["positive"],
        test_size=0.2, random_state=RANDOM_STATE, stratify=df["positive"],
    )
    vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=3, max_features=30000)
    clf = LogisticRegression(max_iter=1000, class_weight="balanced")
    clf.fit(vec.fit_transform(X_train), y_train)

    pred = clf.predict(vec.transform(X_test))
    metrics = {
        "accuracy": float(accuracy_score(y_test, pred)),
        "f1_macro": float(f1_score(y_test, pred, average="macro")),
        "n_train": int(len(X_train)),
        "n_test": int(len(X_test)),
        "cm": confusion_matrix(y_test, pred, labels=[0, 1]),
    }
    return vec, clf, metrics


def global_terms(vec, clf, n=12):
    """Mots qui poussent le plus vers 'positif' et vers 'négatif' (coefficients du modèle)."""
    terms = np.array(vec.get_feature_names_out())
    order = np.argsort(clf.coef_[0])
    pos = [(terms[i], float(clf.coef_[0][i])) for i in order[::-1][:n]]
    neg = [(terms[i], float(clf.coef_[0][i])) for i in order[:n]]
    return pos, neg


def explain(x, vec, clf, n=5):
    """Mots d'un avis qui ont le plus pesé sur la prédiction."""
    row = x.tocoo()
    terms = vec.get_feature_names_out()
    contrib = row.data * clf.coef_[0][row.col]
    pairs = sorted(zip(row.col, contrib), key=lambda t: t[1])
    neg = [(terms[i], float(v)) for i, v in pairs[:n] if v < 0]
    pos = [(terms[i], float(v)) for i, v in pairs[::-1][:n] if v > 0]
    return pos, neg


def top_terms_for_texts(texts, vec, n=12):
    """Mots les plus caractéristiques d'un groupe d'avis (poids TF-IDF moyen)."""
    texts = list(texts)
    if len(texts) < 3:
        return []
    m = np.asarray(vec.transform(texts).mean(axis=0)).ravel()
    terms = vec.get_feature_names_out()
    idx = m.argsort()[::-1][:n]
    return [(terms[i], float(m[i])) for i in idx if m[i] > 0]
