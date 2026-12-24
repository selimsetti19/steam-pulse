import streamlit as st
from data_loader import load_data
from model import train_model
import game_explorer
import analyzer
import quality
import definitions

st.set_page_config(page_title="SteamPulse", page_icon="🎮", layout="wide")


@st.cache_resource
def prepare():
    df = load_data()
    vec, clf, metrics = train_model(df)
    return df, vec, clf, metrics


df, vec, clf, metrics = prepare()

st.title("🎮 SteamPulse")
st.caption("Comprendre les avis des joueurs Steam : où sont les problèmes, et pourquoi.")

tab1, tab2, tab3 = st.tabs(["📊 Game Explorer (BI)", "🧪 Review Analyzer (ML)", "✅ Données & définitions"])
with tab1:
    game_explorer.render(df, vec)
with tab2:
    analyzer.render(df, vec, clf, metrics)
with tab3:
    quality.render(df)
    definitions.render()
