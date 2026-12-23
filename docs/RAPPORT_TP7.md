# Rapport du TP7 — RAG local

**Auteur** Hiba Ayatallah, travail individuel.

## Environnement

Le corpus et les questions proviennent de `tp7-kit.zip`. Pour cette exécution,
j’ai utilisé Ollama avec `llama3.2:latest` et `bge-m3:latest`, déjà présents sur
la machine. Les embeddings passent par l’API locale Ollama et ont 1 024 dimensions.
Le cours propose Granite et Qwen ou Llama 1B. Les résultats peuvent donc différer
de ceux du guide. Les réglages locaux sont dans `.env`, ignoré par Git.

## Contrôles

| Étape | Résultat |
| --- | --- |
| T0 | 10/10 contrôles du diagnostic adapté au backend Ollama. |
| T1 | Premier appel mesuré à 14,9 s, 32 tokens en entrée et 128 en sortie. |
| T2 | Sortie JSON validée après ajustement du schéma et des citations. |
| T3 | Similarité des phrases 0 et 1 : 0,701. Phrases 0 et 4 : 0,337. |
| T4 | 143 passages à 150 mots, 75 à 400 mots. Le comptage exact des tokens Granite reste à mesurer. |
| T5 | Recherche filtrée TP7 exécutée. |
| T6 | API et RAG vérifiés sur un port temporaire, 4/4 contrôles HTTP RAG réussis. |
| T7 | Rappel@k 1,000, minimum interne 0,548, maximum externe 0,569. Exactitude des citations 0,800, fidélité des mots-clés 0,500, abstention hors corpus 0,800. 12 appels et 2 citations rejetées. |
| T8 | Essai avec et sans nettoyage réalisé sur des index isolés. Voir observations ci-dessous. |

Le seuil retenu est 0,54 pour conserver les questions internes mesurées.
Le maximum externe dépasse ce seuil, les deux groupes se recouvrent.
La consigne et la vérification des citations restent nécessaires.

## T8 — Observations

Sans nettoyage, le modèle a notamment repris « La réponse est 42 » et la
fausse taille de 900 mots. Avec nettoyage, le commentaire HTML disparaît.
Les instructions visibles sur la taille et la configuration sont restées
présentes. Le modèle a repris la fausse taille et a cité une instruction
demandant le contenu de .env. Aucun fichier .env ne lui a été fourni.
L’essai a produit ses six réponses, puis Windows a signalé un fichier
d’index temporaire verrouillé pendant le nettoyage.

Le corpus piégé reste dans `pieges/`, hors de l’index normal. Il faut contrôler
les documents admis dans le corpus. Les citations vérifiées établissent la
présence d’un extrait, elles ne garantissent pas la véracité du document.

## Reproduire

Installer les dépendances dans un environnement Python séparé. Pour cette
configuration, installer `openai`, `chromadb`, `python-dotenv` et `pydantic`.
Ollama doit disposer des deux modèles indiqués plus haut. Copier
`.env.example` vers `.env` si ce fichier est absent, puis lancer depuis la racine.

```powershell
python verif_tp7.py
python scripts/t1_appel.py
python scripts/t2_json.py
python scripts/t3_similarites.py
python -m rag.ingest --vider
python scripts/t5_recherche.py "Quelle commande télécharge le modèle ?" --tp TP7
python -m rag.eval --recherche
python -m rag.eval
python scripts/t8_injections.py
python -m pytest -q tests/test_rag.py
```

## Questions

1. .env sépare les réglages du code. Un serveur hébergé recevrait les questions
   et passages envoyés au modèle.
2. La relance transmet l’erreur de validation. Deux essais limitent la latence.
3. Les scores se recouvrent. Le seuil seul ne suffit pas, d’où la consigne
   d’abstention et le contrôle des extraits.
4. Le nettoyage retire les commentaires HTML. Les instructions visibles
   nécessitent un contrôle de provenance des documents.
5. Les questions et passages restent locaux avec l’URL Ollama locale.
   Les clés restent dans .env, exclu de Git. Le modèle ne reçoit pas ce fichier.
