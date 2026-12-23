"""Indexer les documents Markdown du corpus."""
import argparse
import hashlib
import re

from dotenv import load_dotenv

from rag.chunking import decouper
from rag.store import client, collection, corpus_dir, encoder


def ingerer(vider: bool = False) -> int:
    if vider:
        client().delete_collection("cours") if "cours" in [c.name for c in client().list_collections()] else None
    col = collection()
    total = 0
    for fichier in sorted(corpus_dir().glob("*.md")):
        blocs = decouper(fichier.read_text(encoding="utf-8-sig"))
        col.delete(where={"source": fichier.name})
        if not blocs:
            continue
        tp = re.search(r"TP\d+", fichier.name.upper())
        ids = [hashlib.sha256(f"{fichier.name}:{i}".encode()).hexdigest() for i in range(len(blocs))]
        textes = [texte for _, texte in blocs]
        col.upsert(ids=ids, documents=textes, embeddings=encoder(textes),
                   metadatas=[{"source": fichier.name, "section": section,
                               "tp": tp.group() if tp else "AUTRE"} for section, _ in blocs])
        total += len(blocs)
        print(f"{fichier.name} : {len(blocs)} passages")
    return total


if __name__ == "__main__":
    load_dotenv()
    parser = argparse.ArgumentParser()
    parser.add_argument("--vider", action="store_true")
    print(f"{ingerer(parser.parse_args().vider)} passages indexés")
