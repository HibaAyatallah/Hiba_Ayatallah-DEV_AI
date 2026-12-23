# Sentiment App — NLP, MLOps & RAG

<div align="center">

<img src="docs/captures/hiba_ayatallah.jpg" width="180" alt="Hiba Ayatallah">

### Hiba Ayatallah

[![GitHub](https://img.shields.io/badge/GitHub-HibaAyatallah-181717?logo=github)](https://github.com/HibaAyatallah)

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Deployment-2496ED?logo=docker)
![Kubeflow](https://img.shields.io/badge/Kubeflow-MLOps-326CE5)
![Ollama](https://img.shields.io/badge/Ollama-LLM-black)

**Projet individuel — TP1 à TP8**

Module : Développement et déploiement d'applications intelligentes  
Encadrant : Pr. A. Larhlimi

</div>

---

## 📌 Présentation du projet

**Sentiment App** est une application intelligente de traitement automatique du langage naturel (NLP) destinée à l'analyse des sentiments exprimés dans les avis clients.

Ce projet couvre l'ensemble du cycle de développement d'une application d'intelligence artificielle :

- Cadrage métier et préparation de l'environnement.
- Préparation et traitement des données.
- Entraînement et évaluation des modèles de Machine Learning.
- Développement d'une API REST.
- Tests automatisés et assurance qualité.
- Développement d'une interface utilisateur.
- Packaging et conteneurisation avec Docker.
- Intégration d'un assistant intelligent basé sur le RAG.
- Automatisation du pipeline Machine Learning avec Kubeflow.

---

## 🚀 Fonctionnalités principales

### Analyse de sentiment

- Classification automatique des avis clients.
- Détection des sentiments positifs et négatifs.
- Gestion des prédictions indéterminées.
- Affichage du score de confiance.
- Analyse individuelle des avis.
- Traitement par lot à partir de fichiers CSV.
- Exportation des résultats.

### Assistant intelligent RAG

- Recherche dans un corpus documentaire.
- Génération de réponses contextualisées.
- Utilisation d'un modèle Granite via Ollama.
- Stockage vectoriel avec ChromaDB.
- Validation des citations.
- Abstention lorsque le contexte est insuffisant.

### MLOps

- Entraînement et évaluation des modèles.
- Versionnage des métriques.
- Intégration continue avec GitHub Actions.
- Conteneurisation avec Docker.
- Orchestration des pipelines avec Kubeflow.
- Sélection et promotion conditionnelle des modèles.

---

## 🛠️ Technologies utilisées

| Domaine | Technologies |
|---|---|
| Langage | Python 3.11 |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF |
| Classification | Régression logistique |
| Backend | FastAPI |
| Validation | Pydantic v2 |
| Frontend | Streamlit |
| Client web | HTML, CSS, JavaScript |
| API HTTP | HTTPX |
| Intelligence artificielle générative | Ollama, Granite |
| Base de données vectorielle | ChromaDB |
| Conteneurisation | Docker, Docker Compose |
| MLOps | Kubeflow, MLflow (facultatif) |
| Tests | Pytest, Hypothesis |
| Qualité du code | Ruff, Mypy, Pre-commit |
| CI/CD | GitHub Actions |
| Versionnage | Git et GitHub |

---

## 🏗️ Architecture du projet

```mermaid
flowchart TD

    A[Données d'entraînement] --> B[Préparation des données]
    B --> C[Vectorisation TF-IDF]
    C --> D[Régression logistique]
    D --> E[Modèle de sentiment]
    E --> F[API FastAPI]

    G[Interface Streamlit] --> F
    H[Client Web] --> F

    F --> I[Classification]
    I --> J[POSITIF]
    I --> K[NEGATIF]
    I --> L[INDETERMINE]

    G --> M[Assistant RAG]
    M --> N[ChromaDB]
    O[Corpus documentaire] --> N
    N --> P[Ollama - Granite]
    P --> Q[Réponse avec citations]

    R[Pipeline Kubeflow] --> B
    R --> D
```

---

## 📚 Travaux pratiques réalisés

| TP | Thématique | Réalisations |
|---|---|---|
| TP1 | Cadrage et environnement | Définition des besoins métier, configuration de Python et organisation du dépôt GitHub. |
| TP2 | Machine Learning et NLP | Préparation des données, TF-IDF, régression logistique et évaluation du modèle. |
| TP3 | API REST | Développement de l'API FastAPI, validation Pydantic et documentation Swagger. |
| TP4 | Tests et robustesse | Tests aux limites, Hypothesis, seuil d'abstention, jeu d'or et contrôle qualité. |
| TP5 | Interface utilisateur | Développement de Streamlit, analyse par lot, export CSV et tests d'interface. |
| TP6 | Packaging et Docker | Création du paquet Python, CLI, roue Python, Docker et Docker Compose. |
| TP7 | Assistant RAG | Intégration d'Ollama, Granite, ChromaDB, citations et recherche documentaire. |
| TP8 | Kubeflow | Pipeline de préparation, entraînement, sélection et promotion conditionnelle du modèle. |

---

## 📂 Structure du projet

```text
sentiment-app/
│
├── api/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   └── model.py
│
├── ui/
│   ├── __init__.py
│   ├── app.py
│   └── client.py
│
├── web/
│   ├── index.html
│   ├── styles.css
│   └── client.js
│
├── sentiment_app/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   └── predict.py
│
├── src/
│   ├── make_demo.py
│   ├── train.py
│   ├── evaluate.py
│   ├── predict.py
│   ├── courbe_seuil.py
│   └── bilan_jeu_or.py
│
├── models/
│   ├── sentiment.joblib
│   └── metrics.json
│
├── data/
│   ├── sample_reviews.csv
│   ├── demo_reviews.csv
│   ├── jeu_or.csv
│   └── avis_exemple.csv
│
├── tests/
├── docs/
├── Resume/
├── .github/
│
├── requirements.txt
├── requirements-dev.txt
├── requirements.lock
├── pyproject.toml
├── pytest.ini
├── .pre-commit-config.yaml
├── CHANGELOG.md
└── README.md
```

---

## ⚙️ Installation

### 1. Création de l'environnement virtuel

```bash
python -m venv .venv
```

### 2. Activation de l'environnement

**Windows PowerShell :**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS :**

```bash
source .venv/bin/activate
```

### 3. Installation des dépendances

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 4. Entraînement du modèle

```bash
python src/train.py
```

Le modèle entraîné est enregistré dans :

```text
models/sentiment.joblib
```

Les métriques sont enregistrées dans :

```text
models/metrics.json
```

---

## 🌐 Lancement de l'application

### API FastAPI

```bash
uvicorn api.main:app --reload
```

- API : http://localhost:8000
- Swagger : http://localhost:8000/docs

### Interface Streamlit

```bash
streamlit run ui/app.py
```

Interface accessible sur :

http://localhost:8501

### Client web statique

```bash
python -m http.server 5500 --directory web
```

Interface accessible sur :

http://localhost:5500

---

## 🔌 Endpoints de l'API

| Méthode | Endpoint | Description |
|---|---|---|
| GET | `/` | Accueil de l'API |
| GET | `/health` | Vérification de la disponibilité du modèle |
| POST | `/predict` | Analyse du sentiment d'un avis |
| — | `/v1/rag` | Préfixe des routes de l'assistant RAG |

### Exemple de requête

```json
{
  "text": "Livraison rapide, produit conforme, très satisfait."
}
```

### Catégories de prédiction

- `POSITIVE`
- `NEGATIVE`
- `INDETERMINE`

Le résultat comprend également un score de confiance.

---

## 📊 Performances du modèle

Résultats historiques documentés jusqu'au TP6.

| Indicateur | Résultat |
|---|---:|
| F1-score macro du modèle de démonstration | 87,9 % |
| Seuil d'abstention | 60 % |
| Couverture des tests de l'API | 100 % |
| Tests automatisés réussis | 101 |
| Échecs attendus (xfail) | 2 |
| Réduction des erreurs lors de l'étude du seuil | 71,4 % |
| Avis délégués à une revue humaine | 27,6 % |

---

## 🧪 Tests et qualité logicielle

Exécution des tests automatisés :

```bash
pytest -q
```

Vérification de la couverture :

```bash
pytest -q --cov=api --cov-report=term-missing --cov-fail-under=95
```

Vérification du typage :

```bash
mypy api
```

Analyse de la qualité du code :

```bash
ruff check .
```

Exécution des contrôles Pre-commit :

```bash
pre-commit run --all-files
```

---

## 📦 Packaging Python

Installation du paquet :

```bash
pip install -e .
```

Vérification de la version :

```bash
sentiment --version
```

Prédiction en ligne de commande :

```bash
sentiment predict "Excellent produit et service rapide."
```

Démarrage de l'API :

```bash
sentiment serve --port 8000
```

Construction du package Python :

```bash
python -m build --wheel
```

---

## 🐳 Docker — TP6

La conteneurisation permet de faciliter le déploiement des différents composants de l'application :

- API FastAPI.
- Interface Streamlit.
- Service MLflow facultatif.
- Contrôles de santé des services.

Pour les instructions de configuration et de lancement de Docker Compose, consulter :

[Documentation TP6 et TP7](docs/TP6_TP7.md)

---

## 🤖 Assistant RAG — TP7

L'assistant utilise une architecture Retrieval-Augmented Generation permettant de générer des réponses à partir d'un corpus documentaire.

```mermaid
flowchart LR

    A[Question utilisateur] --> B[Recherche documentaire]
    B --> C[ChromaDB]
    C --> D[Documents pertinents]
    D --> E[Ollama - Granite]
    E --> F[Validation des citations]
    F --> G[Réponse finale]
```

### Composants

- **Ollama** : exécution locale du modèle de langage.
- **Granite** : génération de réponses contextualisées.
- **ChromaDB** : stockage et recherche vectorielle.
- **FastAPI** : exposition des fonctionnalités RAG.
- **Streamlit** : interface conversationnelle.

📄 [Rapport TP7](docs/RAPPORT_TP7.md)

---

## ☸️ Pipeline Kubeflow — TP8

Le pipeline Kubeflow automatise les différentes étapes du cycle Machine Learning.

```mermaid
flowchart TD

    A[Préparation des données] --> B[Entraînement]
    B --> C[Évaluation et sélection du modèle]
    C --> D{Critères de promotion satisfaits ?}
    D -->|Oui| E[Promotion du modèle]
    D -->|Non| F[Pas de promotion]
```

Ce pipeline permet de structurer et de reproduire les expérimentations ainsi que d'effectuer une promotion conditionnelle du modèle sélectionné.

📄 [Rapport TP8](docs/RAPPORT_TP8.md)

---

## 📖 Documentation

| Document | Description |
|---|---|
| [Résumé global](Resume/RESUME_GLOBAL.md) | Synthèse du projet |
| [Résumé TP2](Resume/RESUME_TP2.md) | Modélisation Machine Learning |
| [Résumé TP4](Resume/RESUME_TP4.md) | Tests et robustesse |
| [Résumé TP5](Resume/RESUME_TP5.md) | Interface Streamlit |
| [TP6 et TP7](docs/TP6_TP7.md) | Docker et RAG |
| [Rapport TP7](docs/RAPPORT_TP7.md) | Assistant intelligent RAG |
| [Rapport TP8](docs/RAPPORT_TP8.md) | Pipeline Kubeflow |
| [Journal de projet](docs/journal-tp1-tp6.md) | Suivi de l'avancement |

---

## 👩‍💻 Auteure

<div align="center">

<img src="docs/captures/hiba_ayatallah.jpg" width="160" alt="Hiba Ayatallah">

### Hiba Ayatallah

Étudiante ingénieure en 5ᵉ année à l'EMSI Casablanca  
Data Science et Intelligence Artificielle

Projet individuel réalisé dans le cadre du module  
**Développement et déploiement d'applications intelligentes**

[![GitHub](https://img.shields.io/badge/GitHub-HibaAyatallah-black?logo=github)](https://github.com/HibaAyatallah)

</div>

---

<div align="center">

**Sentiment App — Hiba Ayatallah | EMSI | 2026–2027**

</div>
