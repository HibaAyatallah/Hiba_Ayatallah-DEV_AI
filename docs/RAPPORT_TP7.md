# Rapport TP7 — RAG local

## Architecture

La question est encodée avec le modèle multilingue Granite. Chroma recherche les passages
du corpus Markdown. Le seuil peut arrêter la recherche avant l’appel à Ollama. Le modèle
produit un JSON validé par Pydantic. Les citations sont conservées uniquement si leur
extrait figure dans un passage retrouvé.

## Découpage et sécurité

Le découpage suit les titres et limite chaque passage à 150 mots avec 20 mots de
chevauchement. Les commentaires HTML sont retirés par défaut. Les passages sont transmis
comme données et aucun outil n’est fourni au modèle. Seuls des documents fiables doivent
être ajoutés au corpus.

## Vérification locale

Installer les dépendances CPU et RAG selon le README. Lancer `python verif_tp7.py`,
puis `python -m rag.ingest`. Utiliser `python -m rag.eval --recherche` pour mesurer
le rappel et les scores des questions internes et externes. Régler RAG_SEUIL sous
score_top_min_in après mesure et redémarrer l’API. Le seuil seul ne garantit pas
l’abstention des questions hors sujet.

Les résultats chiffrés dépendent de l’index et des modèles installés. Ils restent à
relever sur la machine qui exécute Ollama.

## Questions de synthèse

1. Une image contient des couches, un conteneur ajoute une couche inscriptible.
2. .dockerignore réduit le contexte et exclut les secrets.
3. Copier les dépendances avant le code permet de réutiliser le cache.
4. 0.0.0.0 rend le serveur accessible depuis le port publié.
5. Compose résout le nom de service api sur le réseau interne.
6. .venv contient les bibliothèques, .env contient la configuration.
7. Ajouter un document demande une indexation, sans réentraînement du modèle.
8. Le seuil doit être mesuré sur des questions internes et externes.
9. Après retrait, --vider élimine les anciens passages.
10. Une injection indirecte peut être cachée dans un document du corpus.
