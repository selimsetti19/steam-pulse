from pathlib import Path
import pandas as pd

ROOT = Path(__file__).parent
SAMPLE = ROOT / "reviews_sample.csv"


def load_data():
    if not SAMPLE.exists():
        raise FileNotFoundError(
            "reviews_sample.csv introuvable. Lance d'abord: python make_sample.py (voir README)."
        )
    df = pd.read_csv(SAMPLE)

    # nettoyage
    df = df.dropna(subset=["app_name", "review_text"])
    df["review_text"] = df["review_text"].astype(str).str.strip()
    df = df[df["review_text"] != ""]

    # on retire seulement les doublons de textes longs (copier-coller / spam);
    # "good" ou "10/10" écrits par des joueurs différents sont des avis légitimes
    is_long = df["review_text"].str.len() >= 30
    df = pd.concat([df[~is_long], df[is_long].drop_duplicates(subset=["app_id", "review_text"])])

    df = df[df["review_score"].isin([-1, 1])]

    # colonnes calculées
    df["positive"] = (df["review_score"] == 1).astype(int)   # 1 = avis recommandé
    df["helpful"] = (df["review_votes"] > 0).astype(int)     # 1 = jugé utile
    if "text_len" not in df.columns:
        df["text_len"] = df["review_text"].str.len()
    return df.reset_index(drop=True)