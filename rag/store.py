"""Index persistant Chroma et embeddings multilingues chargés à la demande."""
import json
import os
import urllib.request
from functools import lru_cache
from pathlib import Path

EMB_MODEL = "ibm-granite/granite-embedding-107m-multilingual"


@lru_cache(maxsize=1)
def embedding():
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(os.getenv("EMB_MODEL", EMB_MODEL)).float()


def encoder(textes: list[str]) -> list[list[float]]:
    if os.getenv("EMB_BACKEND", "sentence-transformers") == "ollama":
        url = os.getenv("OLLAMA_EMBED_URL", "http://localhost:11434/api/embed")
        vecteurs = []
        for i in range(0, len(textes), 16):
            donnees = json.dumps({"model": os.getenv("EMB_MODEL", "bge-m3:latest"),
                                  "input": textes[i:i + 16]}).encode()
            requete = urllib.request.Request(url, data=donnees,
                                             headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(requete, timeout=180) as reponse:
                vecteurs.extend(json.load(reponse)["embeddings"])
        return vecteurs
    return embedding().encode(textes, normalize_embeddings=True).tolist()


@lru_cache(maxsize=1)
def client():
    import chromadb
    from chromadb.config import Settings

    return chromadb.PersistentClient(path=os.getenv("CHROMA_DIR", "data/chroma"),
                                     settings=Settings(anonymized_telemetry=False))


def collection():
    return client().get_or_create_collection("cours", metadata={"hnsw:space": "cosine"})


def rechercher(question: str, k: int = 4, tp: str | None = None) -> list[dict]:
    col = collection()
    if not col.count():
        return []
    filtres = {"where": {"tp": tp}} if tp else {}
    resultat = col.query(query_embeddings=encoder([question]), n_results=min(k, col.count()),
                         include=["documents", "metadatas", "distances"], **filtres)
    return [{**meta, "texte": doc, "score": max(0.0, 1.0 - distance)}
            for doc, meta, distance in zip(resultat["documents"][0], resultat["metadatas"][0],
                                            resultat["distances"][0], strict=True)]


def corpus_dir() -> Path:
    return Path("data/corpus")
