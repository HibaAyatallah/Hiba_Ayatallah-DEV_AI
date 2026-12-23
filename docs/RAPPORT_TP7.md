# Rapport du TP7 — RAG local

**Auteur** Hiba Ayatallah, travail individuel.

## Architecture

Le corpus officiel du kit contient quatre documents Markdown. Les passages sont
découpés par section, avec une limite de 150 mots et un chevauchement de 20 mots.
Granite encode les passages pour ChromaDB. La recherche fournit les sources à
Ollama lorsque le score dépasse le seuil. Pydantic valide le JSON et le code
vérifie les extraits cités. Une réponse sans citation vérifiable entraîne une
abstention.

Les commentaires HTML sont retirés à l’ingestion. Le fichier piégé reste dans
`pieges/`, hors du corpus normal. Les passages sont traités comme des données
et le modèle ne dispose d’aucun outil.

## Contrôles et mesures

| Contrôle | État |
| --- | --- |
| T0 | Le diagnostic local précédent a obtenu 4/12. Ollama et les dépendances RAG restent à installer dans cet environnement. |
| T1–T3 | Scripts d’appel, JSON et similarités disponibles dans `scripts/`. Latences et scores réels non mesurés. |
| T4 | Découpage configurable dans `rag/chunking.py`. Comptage des tokens tronqués à mesurer avec Granite. |
| T5–T7 | Recherche, seuil et évaluation disponibles. Les mesures sur le corpus officiel restent à relever. |
| T8 | Nettoyage des commentaires et rejet des citations testés automatiquement. Essai réel avec le modèle restant à faire. |

Les huit tests unitaires RAG passent sans service externe. Ils ne valident pas
le modèle d’embedding ni les réponses d’Ollama.

## Reproduction

Depuis la racine, préparer Ollama et les dépendances selon
[TP6_TP7.md](TP6_TP7.md), puis lancer `python verif_tp7.py`,
`python -m rag.ingest --vider`, `python -m rag.eval --recherche` et
`python -m rag.eval`. Comparer le seuil au score minimal des questions internes
et au score maximal des questions externes. Tester le document piégé dans un
corpus temporaire, avec puis sans nettoyage.

## Discussion

1. **Configuration** — Le fichier .env permet de changer le serveur et le modèle
   sans modifier le code. Une API hébergée reçoit les questions et passages.
2. **JSON** — Le second essai reçoit la sortie invalide et une demande de correction.
   Limiter les essais évite des appels sans fin.
3. **Seuil** — Des questions hors corpus peuvent obtenir un score élevé. La consigne
   d’abstention et la vérification des citations complètent le seuil.
4. **Injections** — Le nettoyage retire les commentaires HTML. Les instructions
   visibles restent possibles. Le contrôle du corpus, la consigne système et
   l’absence d’outils limitent leur effet.
5. **Confidentialité** — Questions, passages et clés doivent rester protégés.
   Utiliser une URL locale, limiter les accès au corpus et exclure .env de Git.
