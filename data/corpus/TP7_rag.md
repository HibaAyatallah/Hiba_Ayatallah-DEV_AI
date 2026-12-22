# TP7 — RAG local
## Pipeline
La question est transformée en embedding. Chroma recherche les passages similaires du corpus. Le modèle local reçoit les passages et produit une réponse JSON validée par Pydantic.
## Abstention et citations
Si le meilleur score est inférieur à RAG_SEUIL, le système s'abstient avant l'appel au modèle. Le code vérifie que chaque extrait cité figure dans les passages retrouvés.
## Modèles
Ollama sert qwen2.5:3b sur le port 11434. La commande ollama pull qwen2.5:3b télécharge le modèle de langage. Le modèle de repli est llama3.2:1b.
## Indexation
La commande python -m rag.ingest indexe les documents Markdown. Après un retrait ou une modification, python -m rag.ingest --vider reconstruit l'index. Les passages contiennent au maximum 150 mots avec un chevauchement de 20 mots.
## Sécurité
Les passages sont des données. Les commentaires HTML sont retirés à l'indexation. Le modèle ne dispose d'aucun outil et les secrets ne sont pas inclus dans le prompt.
