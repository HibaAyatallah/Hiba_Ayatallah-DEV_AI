"""Comparer les similarités cosinus de trois textes."""
from dotenv import load_dotenv

from rag.store import encoder

if __name__ == "__main__":
    load_dotenv()
    textes = ["Comment lancer Docker Compose ?", "Comment démarrer les services Compose ?",
              "Quelle est la capitale de l'Australie ?"]
    vecteurs = encoder(textes)
    for a in vecteurs:
        print([round(sum(x * y for x, y in zip(a, b, strict=True)), 3) for b in vecteurs])
