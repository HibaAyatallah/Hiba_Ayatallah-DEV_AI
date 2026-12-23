"""Comparer les similarités cosinus de trois textes."""
import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rag.store import encoder  # noqa: E402

if __name__ == "__main__":
    load_dotenv()
    textes = ["Comment réserver un billet de train ?",
              "Acheter un titre de transport pour voyager en TGV",
              "La moyenne d'un échantillon estime l'espérance",
              "Calculer un intervalle de confiance à 95 %",
              "Mon chat dort sur le canapé"]
    vecteurs = encoder(textes)
    for a in vecteurs:
        print([round(sum(x * y for x, y in zip(a, b, strict=True)), 3) for b in vecteurs])
