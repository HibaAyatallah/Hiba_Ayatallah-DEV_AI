"""Afficher les passages retrouvés sans appeler le modèle de langage."""
import argparse
import json
import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rag.store import rechercher

if __name__ == "__main__":
    load_dotenv()
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--tp")
    args = parser.parse_args()
    print(json.dumps(rechercher(args.question, tp=args.tp), ensure_ascii=False, indent=2))
