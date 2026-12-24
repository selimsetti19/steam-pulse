"""Télécharge le dataset Steam Reviews depuis Kaggle et le copie dans data/dataset.csv.

Usage:
    pip install kagglehub
    python download_data.py
Si ça échoue (login Kaggle), télécharge le CSV à la main et mets-le dans data/.
"""
from pathlib import Path
import shutil
import kagglehub

path = Path(kagglehub.dataset_download("andrewmvd/steam-reviews"))
csvs = sorted(path.rglob("*.csv"), key=lambda p: p.stat().st_size, reverse=True)
if not csvs:
    raise SystemExit(f"Aucun CSV trouvé dans {path}")

dest = Path(__file__).parent / "data"
dest.mkdir(exist_ok=True)
shutil.copy(csvs[0], dest / "dataset.csv")
print("OK :", dest / "dataset.csv")
