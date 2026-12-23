# Docker et tableau de bord

Depuis la racine du dépôt, entraîner le modèle avec `python src/train.py`.

## TP6

```powershell
docker compose build
docker compose up -d --wait
docker compose ps
python scripts/smoke_test.py
docker compose --profile tracking up -d mlflow
docker compose down
```

L’interface est disponible sur http://localhost:8501 et l’API sur http://localhost:8000.
Le profil tracking ajoute MLflow sur le port 5000. Le modèle est monté en lecture seule.

## TP7

La configuration locale utilise Ollama pour la génération et les embeddings.
Installer les dépendances légères et disposer de `llama3.2:latest` et
`bge-m3:latest` dans Ollama.

```powershell
python -m pip install -r requirements-rag-ollama.txt
Copy-Item .env.example .env  # seulement si .env est absent
python verif_tp7.py
python -m rag.ingest --vider
python -m rag.eval --recherche
python -m rag.eval
```

Pour utiliser Granite avec sentence-transformers à la place, régler
`EMB_BACKEND=sentence-transformers`, `EMB_MODEL` et installer les dépendances
complètes ci-dessous. Reconstruire l’index après tout changement de modèle.

```powershell
ollama pull qwen2.5:3b
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements-rag.txt
python -m pip install -r requirements-ui.txt
python -c "from sentence_transformers import SentenceTransformer; print(SentenceTransformer('ibm-granite/granite-embedding-107m-multilingual').encode(['test']).shape)"
```

Copier .env.example vers .env si ce fichier n’existe pas. Pour le premier téléchargement,
définir HF_HUB_OFFLINE=0 dans la session, puis revenir à 1 après téléchargement.

```powershell
python verif_tp7.py
python -m rag.ingest
python -m rag.eval --recherche
uvicorn api.main:app --port 8000
```

Dans un autre terminal, lancer `python -m streamlit run dashboard/app.py --server.port 8503`.
Le tableau de bord présente l’état des services, l’analyse de sentiment et les réponses
du cours. Après modification ou retrait d’un document, utiliser
`python -m rag.ingest --vider` puis redémarrer l’API.

Les scripts t1_appel.py, t2_json.py et t3_similarites.py illustrent les appels,
la validation JSON et les similarités. Les mesures doivent être réalisées localement.
