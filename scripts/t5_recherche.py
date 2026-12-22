"""Afficher les passages retrouvés sans appeler le modèle de langage."""
import argparse
import json

from rag.store import rechercher

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--tp")
    args = parser.parse_args()
    print(json.dumps(rechercher(args.question, tp=args.tp), ensure_ascii=False, indent=2))
