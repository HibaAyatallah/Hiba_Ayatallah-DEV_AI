"""Recherche, abstention et vérification des citations."""
import os
import time

from llm.client import RagAnswer, generer
from rag.store import rechercher


def repondre(question: str, k: int = 4, tp: str | None = None) -> dict:
    debut = time.perf_counter()
    sources = rechercher(question, k, tp)
    seuil = float(os.getenv("RAG_SEUIL", "0.65"))
    appele = bool(sources and sources[0]["score"] >= seuil)
    if appele:
        answer = generer(question, sources)
    else:
        answer = RagAnswer(reponse="Les passages disponibles ne permettent pas de répondre.",
                           hors_corpus=True, confiance=0)
    citations = [c for c in answer.citations
                 if c.extrait.strip() and any(
                     p["source"] == c.source and p["section"] == c.section and c.extrait in p["texte"]
                     for p in sources)]
    rejetees = len(answer.citations) - len(citations)
    if not citations and not answer.hors_corpus:
        answer = answer.model_copy(update={"hors_corpus": True,
                                          "reponse": "Aucune citation vérifiable ne permet de répondre."})
    answer = answer.model_copy(update={"citations": citations})
    return {"answer": answer.model_dump(), "sources": sources, "llm_appele": appele,
            "citations_rejetees": rejetees, "latence_s": round(time.perf_counter() - debut, 3)}
