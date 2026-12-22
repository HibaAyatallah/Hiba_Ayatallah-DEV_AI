"""Évaluer la recherche sur des questions du corpus."""
import argparse
import json
from pathlib import Path

from rag.generate import repondre
from rag.store import rechercher


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--recherche", action="store_true")
    args = parser.parse_args()
    cas = json.loads(Path("data/rag_questions.json").read_text(encoding="utf-8"))
    scores_in, scores_out, hits = [], [], []
    for item in cas:
        sources = rechercher(item["question"])
        score = sources[0]["score"] if sources else 0
        attendu = item["source"]
        (scores_in if attendu else scores_out).append(score)
        if attendu:
            hits.append(any(s["source"] == attendu for s in sources))
        if not args.recherche:
            print(item["question"], repondre(item["question"])["answer"])
    print(f"rappel@k {sum(hits) / len(hits):.3f}" if hits else "Aucun cas interne")
    print(f"score_top_min_in {min(scores_in, default=0):.3f}")
    print(f"score_top_max_out {max(scores_out, default=0):.3f}")


if __name__ == "__main__":
    main()
