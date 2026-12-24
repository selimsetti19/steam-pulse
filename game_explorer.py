import pandas as pd
import plotly.express as px
import streamlit as st
from config import MIN_REVIEWS_PER_GAME, RISK_TOP_N, TOP_TERMS
from model import top_terms_for_texts


def game_table(df):
    g = (df.groupby(["app_id", "app_name"])
           .agg(reviews=("positive", "size"),
                positive_rate=("positive", "mean"),
                helpful_rate=("helpful", "mean"),
                avg_len=("text_len", "mean"))
           .reset_index())
    return g[g.reviews >= MIN_REVIEWS_PER_GAME].copy()


def _terms_chart(terms, title):
    t = pd.DataFrame(terms, columns=["mot", "poids"])
    fig = px.bar(t, x="poids", y="mot", orientation="h", title=title)
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    return fig


def render(df, vec):
    st.header("Which games need attention first?")
    g = game_table(df)
    if g.empty:
        st.warning("Pas assez d'avis par jeu dans l'échantillon (voir MIN_REVIEWS_PER_GAME dans config.py).")
        return

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Avis analysés", f"{len(df):,}")
    c2.metric("Jeux analysés", f"{len(g):,}")
    c3.metric("% avis positifs", f"{df.positive.mean():.0%}")
    c4.metric("% avis utiles", f"{df.helpful.mean():.0%}")

    top = g.nlargest(15, "reviews")
    fig = px.bar(top, x="reviews", y="app_name", orientation="h",
                 color="positive_rate", color_continuous_scale="RdYlGn", range_color=[0, 1],
                 title="Volume d'avis (top 15 jeux), couleur = % positifs")
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig)

    a, b = st.columns(2)
    a.plotly_chart(px.scatter(g, x="reviews", y="positive_rate", hover_name="app_name",
                              log_x=True, opacity=0.6,
                              title="Volume d'avis vs % positifs (1 point = 1 jeu)"))
    ln = (df.groupby("positive").text_len.mean()
            .rename(index={0: "Négatif", 1: "Positif"}).reset_index())
    b.plotly_chart(px.bar(ln, x="positive", y="text_len",
                          title="Longueur moyenne d'un avis (caractères)"))

    # --- Decision to investigate ---
    q75 = g.reviews.quantile(0.75)
    risk = g[g.reviews >= q75].nsmallest(RISK_TOP_N, "positive_rate")
    worst = risk.iloc[0]
    st.warning(f"🎯 **Decision to investigate**: **{worst.app_name}** has a high review volume "
               f"but only {worst.positive_rate:.0%} positive reviews. Correlation ≠ causation.")
    show = risk[["app_name", "reviews", "positive_rate", "helpful_rate"]].copy()
    show["positive_rate"] = (show.positive_rate * 100).round(1)
    show["helpful_rate"] = (show.helpful_rate * 100).round(1)
    show.columns = ["Jeu", "Avis", "% positifs", "% utiles"]
    st.dataframe(show, hide_index=True)

    # --- Drill-down ---
    st.subheader("🔎 Game drill-down")
    names = g.sort_values("reviews", ascending=False).app_name.tolist()
    game = st.selectbox("Choisir un jeu", names)
    sub = df[df.app_name == game]
    m1, m2, m3 = st.columns(3)
    m1.metric("Avis", f"{len(sub):,}")
    m2.metric("% positifs", f"{sub.positive.mean():.0%}",
              f"{(sub.positive.mean() - df.positive.mean()) * 100:+.0f} pts vs moyenne")
    m3.metric("% utiles", f"{sub.helpful.mean():.0%}")

    neg_terms = top_terms_for_texts(sub[sub.positive == 0].review_text, vec, TOP_TERMS)
    pos_terms = top_terms_for_texts(sub[sub.positive == 1].review_text, vec, TOP_TERMS)
    l, r = st.columns(2)
    if neg_terms:
        l.plotly_chart(_terms_chart(neg_terms, "😡 De quoi les joueurs se plaignent"))
    else:
        l.info("Pas assez d'avis négatifs pour ce jeu.")
    if pos_terms:
        r.plotly_chart(_terms_chart(pos_terms, "😍 Ce que les joueurs aiment"))
    else:
        r.info("Pas assez d'avis positifs pour ce jeu.")

    with st.expander("Exemples d'avis négatifs"):
        for t in sub[sub.positive == 0].review_text.head(5):
            st.text(t)
