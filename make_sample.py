"""Construit reviews_sample.csv à partir du dataset complet (6,4 M d'avis).

Usage : mettre le CSV Kaggle dans data/ (dataset.csv ou reviews.csv), puis
    python make_sample.py
L'échantillon est reproductible (random_state=42).
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).parent
DATA = ROOT / "data"
OUT = ROOT / "reviews_sample.csv"

TARGET_ROWS = 40_000      # taille de l'échantillon publié sur GitHub
TOTAL_ROWS = 6_400_000    # volume indicatif du dataset complet
MAX_CHARS = 300           # texte tronqué pour garder un fichier léger
RANDOM_STATE = 42


def find_source():
    for name in ("reviews.csv", "dataset.csv"):
        if (DATA / name).exists():
            return DATA / name
    csvs = sorted(DATA.glob("*.csv")) if DATA.exists() else []
    if csvs:
        return csvs[0]
    raise FileNotFoundError("Aucun CSV trouvé dans data/. Télécharge le dataset Steam Reviews (Kaggle).")


def main():
    src = find_source()
    print("Source :", src)
    frac = min(1.0, TARGET_ROWS / TOTAL_ROWS * 1.05)
    parts = []
    for chunk in pd.read_csv(src, chunksize=500_000, on_bad_lines="skip"):
        parts.append(chunk.sample(frac=frac, random_state=RANDOM_STATE))
    df = pd.concat(parts, ignore_index=True)
    df = df.sample(min(TARGET_ROWS, len(df)), random_state=RANDOM_STATE).reset_index(drop=True)

    df["review_text"] = df["review_text"].fillna("").astype(str)
    df["text_len"] = df["review_text"].str.len()          # longueur d'origine, avant troncature
    df["review_text"] = df["review_text"].str.slice(0, MAX_CHARS)

    df.to_csv(OUT, index=False)
    print(f"OK : {len(df):,} avis écrits dans {OUT.name}")
    print("Colonnes :", df.columns.tolist())


if __name__ == "__main__":
    main()
