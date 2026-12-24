import streamlit as st


def render(df):
    st.subheader("✅ Data quality")
    checks = {
        "Pas de doublons de textes longs (30+ caractères)": not df[df.review_text.str.len() >= 30].duplicated(["app_id", "review_text"]).any(),        "Pas de valeurs manquantes (app_name, review_text)": bool(df[["app_name", "review_text"]].notna().all().all()),
        "review_score vaut seulement -1 ou 1": bool(df.review_score.isin([-1, 1]).all()),
        "review_votes >= 0": bool((df.review_votes >= 0).all()),
        "Aucun texte vide": bool((df.review_text.str.len() > 0).all()),
    }
    for name, ok in checks.items():
        st.write("✅" if ok else "❌", name)
    st.success(f"Quality checks: {sum(checks.values())}/{len(checks)} passed")
    st.write(f"Échantillon : {len(df):,} avis, {df.app_id.nunique():,} jeux, "
             f"{df.positive.mean():.0%} d'avis positifs (classes déséquilibrées).")
    st.caption("Échantillon aléatoire reproductible (random_state=42) du dataset complet. "
               "Textes tronqués à 300 caractères, avis en anglais.")
