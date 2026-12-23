# Rapport du TP 8

**Auteur** Hiba Ayatallah, travail individuel. Étiquette prévue pour le rendu `tp8`.

Le pipeline utilise maintenant le CSV du kit officiel. Il nettoie les textes,
retire les doublons et effectue un découpage stratifié avec une graine de 42.
Les mesures suivantes proviennent d’exécutions Docker locales.

## T1 — Seuil 0,80

```text
train : 217 avis, test : 73 avis
ngram_max = 1 : F1 macro = 0.8445
ngram_max = 2 : F1 macro = 0.8368
ngram_max = 3 : F1 macro = 0.7693
Meilleur F1 : 0.8445
Modèle promu (F1 = 0.8445)
```

## T2 — Graphe du workflow

```text
                  preparer
                 /   |   \
              essai1  2    3   (4 ajouté en T4)
                 \   |   /
                   choisir
                   /     \
         F1 >= seuil      F1 < seuil
              v                v
          promouvoir      signaler_refus
```

La compilation finale contient cinq lignes `image:` et deux conditions
complémentaires. Les essais utilisent les sorties de préparation. La sélection
collecte leurs scores et modèles. Les branches dépendent de la sélection.

## T3 — Seuil 0,85

`Refus : F1 = 0.8445, sous le seuil 0.85`. Le pipeline termine avec succès.
Sans signal de refus, la supervision pourrait laisser croire qu’un nouveau
champion a été publié. Une alerte doit distinguer le refus d’une panne.

## T4 — Cache

| Lancement | Durée mesurée | Étapes |
| --- | --- | --- |
| Premier, cache actif | 5,06 s | Préparation, trois essais, sélection, promotion |
| Deuxième | 0,09 s | Résultats réutilisés |
| Ajout de ngram 4 | 2,20 s | Nouvel essai, sélection, promotion |

Le nouvel essai donne 0,7564. Le temps dépend de la machine.

## T5 — Signalement

```python
@dsl.component(base_image=IMAGE, install_kfp_package=False)
def signaler_refus(f1: float, seuil: float):
    print(f"Refus : F1 = {f1:.4f}, sous le seuil {seuil:.2f}")
```

À 0,80, le modèle est promu avec F1 = 0,8445. À 0,85, le refus est affiché.
Les deux branches sont exclusives et les exécutions se terminent avec succès.

## Discussion

1. Préparer une seule fois garantit un découpage commun aux essais.
2. ParallelFor décrit les répétitions. Le moteur local peut les exécuter
   séquentiellement, un cluster peut les répartir.
3. Le seuil protège la promotion. Le refus doit être visible dans la supervision.
4. Le cache réutilise les sorties des tâches inchangées. Ajouter un essai
   invalide la sélection si ses entrées changent.
5. Un jeu de validation distinct du test final et des données représentatives
   sont nécessaires avant une promotion en production.

## Reproduction

Depuis `tp8/`, lancer `docker build -t tp8-kfp .`, puis
`docker run --rm -v "${PWD}:/app" -w /app tp8-kfp python lancer.py 0.80`.
Ajouter `--cache` pour activer le cache. Compiler avec la même commande
en remplaçant la fin par `python pipeline.py`.


## Interface Kubeflow

### T7 — Préparation du cluster

`tp8/Dockerfile.cluster` embarque le CSV dans l’image `tp8-kfp:cluster`.
`tp8/pipeline_cluster.py` lit ce fichier depuis `/donnees/demo_reviews.csv`.
La compilation génère cinq références à cette image dans
`pipeline_cluster.yaml`, fichier généré et ignoré par Git.

Depuis `tp8`, reconstruire et compiler avec PowerShell.

~~~powershell
docker build -f Dockerfile.cluster -t tp8-kfp:cluster data
docker run --rm -v "${PWD}:/app" -w /app tp8-kfp:latest python pipeline_cluster.py
~~~

### Questions

1. Le T1 local exécute les composants dans le moteur local. Sur le cluster,
   chaque tâche démarre dans un pod et les échanges d’artefacts ajoutent du temps.
   Les durées mesurées sur le cluster restent à renseigner après exécution.
2. Le bloc `ParallelFor` autorise des essais simultanés. Les horaires de début
   et de fin des tâches dans le graphe permettent de vérifier leur chevauchement.
3. Les pods ne voient pas les fichiers du poste. Le CSV est embarqué dans
   l’image pour ce petit jeu. Pour 10 Go, je choisirais un stockage objet
   accessible aux pods, avec une référence versionnée et des droits limités.
4. Kubeflow montre les dépendances, les pods, les journaux et le cache.
   MLflow permet de comparer les paramètres, métriques et modèles des essais.

### Exécutions et captures

Les captures et les durées doivent provenir des exécutions réelles dans
Kubeflow. Les résultats locaux présentés plus haut ne constituent pas des
mesures du cluster.
