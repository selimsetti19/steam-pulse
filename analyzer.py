import pandas as pd
import plotly.express as px
import streamlit as st
from config import TOP_TERMS
from model import explain, global_terms

EXAMPLES = {
    "(écrire mon propre avis)": "",
    "Positif": "Amazing game, great graphics and a really fun story. Highly recommend it!",
    "Négatif": "Constant crashes and terrible servers. Waste of money, do not buy.",
    "Mitigé": "Good idea but full of bugs and the matchmaking is awful.",
}


def _bar(terms, title):
    t = pd.DataFrame(terms, columns=["mot", "poids"])
    t["poids"] = t["poids"].abs()
    fig = px.bar(t, x="poids", y="mot", orientation="h", title=title)
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    return fig


def render(df, vec, clf, metrics):
    st.header("🧪 Review Analyzer")
    st.caption("Modèle : TF-IDF + régression logistique, entraîné sur les avis de l'échantillon (en anglais).")

    ex = st.selectbox("Exemple", list(EXAMPLES))
    text = st.text_area("Écris ou colle un avis Steam (en anglais)", value=EXAMPLES[ex], height=120)

    if text.strip():
        x = vec.transform([text])
        p = float(clf.predict_proba(x)[0][1])
        c1, c2 = st.columns(2)
        c1.metric("Prédiction", "👍 Recommandé" if p >= 0.5 else "👎 Non recommandé")
        c2.metric("Probabilité d'un avis positif", f"{p:.0%}")
        st.progress(p)
        pos, neg = explain(x, vec, clf, n=5)
        a, b = st.columns(2)
        a.write("**Mots qui poussent vers positif** : " + (", ".join(w for w, _ in pos) or "aucun"))
        b.write("**Mots qui poussent vers négatif** : " + (", ".join(w for w, _ in neg) or "aucun"))

    st.subheader("Performance du modèle (jeu de test)")
    m1, m2, m3 = st.columns(3)
    m1.metric("Accuracy", f"{metrics['accuracy']:.1%}")
    m2.metric("F1 (macro)", f"{metrics['f1_macro']:.2f}")
    m3.metric("Avis de test", f"{metrics['n_test']:,}")
    cm = px.imshow(metrics["cm"], text_auto=True, color_continuous_scale="Blues",
                   x=["Prédit négatif", "Prédit positif"], y=["Réel négatif", "Réel positif"],
                   title="Matrice de confusion")
    st.plotly_chart(cm)

    pos_g, neg_g = global_terms(vec, clf, TOP_TERMS)
    l, r = st.columns(2)
    l.plotly_chart(_bar(pos_g, "Mots les plus positifs"))
    r.plotly_chart(_bar(neg_g, "Mots les plus négatifs"))
