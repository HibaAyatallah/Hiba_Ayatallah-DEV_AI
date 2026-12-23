"""Vérifier une réponse JSON structurée du modèle local."""
import sys
from pathlib import Path

from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from llm.client import generer  # noqa: E402

if __name__ == "__main__":
    load_dotenv()
    print(generer("Quelle commande télécharge le modèle de langage ?", [
        {"source": "TP7_prerequis.md", "section": "3. Télécharger le modèle de langage",
         "texte": "La commande ollama pull qwen2.5:3b télécharge le modèle."}
    ]).model_dump_json(indent=2))
