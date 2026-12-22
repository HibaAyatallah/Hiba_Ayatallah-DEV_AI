"""Vérifier une réponse JSON structurée du modèle local."""
from dotenv import load_dotenv

from llm.client import generer

if __name__ == "__main__":
    load_dotenv()
    print(generer("Qu'est-ce qu'une API ?", [
        {"source": "TP6_docker.md", "section": "Compose",
         "texte": "Dans Compose, l'interface appelle l'API à son adresse réseau."}
    ]).model_dump_json(indent=2))
