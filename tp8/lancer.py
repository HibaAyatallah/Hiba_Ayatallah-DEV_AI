"""Exécute les composants du pipeline localement avec KFP."""
import argparse
import os
import time
from pathlib import Path

from kfp import local
from pipeline import pipeline_sentiment


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("seuil", type=float, nargs="?", default=0.80)
    parser.add_argument("--cache", action="store_true")
    parser.add_argument("--source", type=Path,
                        default=Path(__file__).resolve().parent / "data/demo_reviews.csv")
    args = parser.parse_args()
    if not 0 <= args.seuil <= 1:
        parser.error("Le seuil doit être compris entre 0 et 1.")
    dossier = Path(__file__).resolve().parent / "local_outputs"
    local.init(runner=local.SubprocessRunner(use_venv=False),
               pipeline_root=str(dossier), enable_caching=args.cache,
               cache_root=os.getenv("TP8_CACHE_DIR", str(dossier / ".kfp_cache")))
    debut = time.perf_counter()
    pipeline_sentiment(source=args.source.read_text(encoding="utf-8"), seuil=args.seuil)
    print(f"Durée : {time.perf_counter() - debut:.2f} s")


if __name__ == "__main__":
    main()
