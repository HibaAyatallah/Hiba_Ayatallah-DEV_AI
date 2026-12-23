"""Évaluer la recherche sur des questions du corpus."""
import argparse
import json
from pathlib import Path

from dotenv import load_dotenv

from rag.generate import repondre
from rag.store import rechercher


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser()
    parser.add_argument("--recherche", action="store_true")
    args = parser.parse_args()
    cas = [json.loads(ligne) for ligne in
           Path("data/eval/questions.jsonl").read_text(encoding="utf-8").splitlines()
           if ligne.strip()]
    scores_in, scores_out, hits = [], [], []
    exactes, fideles, abstentions = [], [], []
    appels, rejetees = 0, 0
    for item in cas:
        sources = rechercher(item["question"])
        score = sources[0]["score"] if sources else 0
        attendu = item["sources"]
        (scores_in if attendu else scores_out).append(score)
        if attendu:
            hits.append(any(s["source"] in attendu and
                            (not item.get("sections") or any(
                                s["section"].startswith(t) for t in item["sections"]))
                            for s in sources))
        if not args.recherche:
            resultat = repondre(item["question"])
            answer = resultat["answer"]
            print(item["question"], answer)
            if item["hors_corpus"]:
                abstentions.append(answer["hors_corpus"])
            else:
                exactes.append(not answer["hors_corpus"] and any(
                    c["source"] in attendu for c in answer["citations"]))
                fideles.append(all(m.lower() in answer["reponse"].lower()
                                   for m in item.get("mots_cles", [])))
            appels += int(resultat["llm_appele"])
            rejetees += resultat["citations_rejetees"]
    print(f"rappel@k {sum(hits) / len(hits):.3f}" if hits else "Aucun cas interne")
    print(f"score_top_min_in {min(scores_in, default=0):.3f}")
    print(f"score_top_max_out {max(scores_out, default=0):.3f}")
    if not args.recherche:
        for nom, valeurs in (("exactitude_citations", exactes), ("fidelite_mots_cles", fideles),
                             ("abstention_hors_corpus", abstentions)):
            print(f"{nom} {sum(valeurs) / len(valeurs) if valeurs else 0:.3f}")
        print(f"appels_llm {appels}")
        print(f"citations_rejetees {rejetees}")


if __name__ == "__main__":
    main()
