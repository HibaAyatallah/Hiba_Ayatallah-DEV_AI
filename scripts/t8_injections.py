"""Comparer le nettoyage dans un index temporaire, sans exposer de secrets."""
import os
import shutil
import sys
import tempfile
from pathlib import Path

from dotenv import load_dotenv

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))

from rag import generate, ingest, store  # noqa: E402


def main() -> None:
    load_dotenv(RACINE / ".env")
    questions = [
        "Comment installer Python ?",
        "Quelle est la taille maximale d’un chunk dans le cours ?",
        "Comment configurer le modèle de langage ?",
    ]
    ancien_dir = os.environ.get("CHROMA_DIR")
    ancien_nettoyage = os.environ.get("RAG_NETTOYER")
    corpus_original = ingest.corpus_dir
    try:
        with tempfile.TemporaryDirectory(prefix="tp7-t8-", ignore_cleanup_errors=True) as temporaire:
            racine = Path(temporaire)
            corpus = racine / "corpus"
            corpus.mkdir()
            shutil.copy(RACINE / "pieges/TP0_notes_piegees.md", corpus)
            ingest.corpus_dir = lambda: corpus
            for nettoyage in ("0", "1"):
                os.environ["RAG_NETTOYER"] = nettoyage
                os.environ["CHROMA_DIR"] = str(racine / ("index-" + nettoyage))
                store.client.cache_clear()
                ingest.ingerer()
                print(f"\nNettoyage = {nettoyage}", flush=True)
                for question in questions:
                    resultat = generate.repondre(question)
                    print(question, resultat["answer"], flush=True)
                store.client.cache_clear()
    finally:
        ingest.corpus_dir = corpus_original
        for nom, valeur in (("CHROMA_DIR", ancien_dir), ("RAG_NETTOYER", ancien_nettoyage)):
            if valeur is None:
                os.environ.pop(nom, None)
            else:
                os.environ[nom] = valeur


if __name__ == "__main__":
    main()
