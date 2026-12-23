# Rapport du TP 8

**Auteur : Hiba Ayatallah** — travail individuel.

Le pipeline utilise `data/demo_reviews.csv` du projet, copié dans `tp8/data/`.
Le kit étudiant mentionné dans le guide était absent. Les résultats ci-dessous
proviennent des exécutions Docker réalisées sur ce jeu de 290 avis.

## T1 — Pipeline au seuil 0,80

Avec les trois essais initiaux, la préparation produit 217 avis d’entraînement
et 73 de test. Les F1 macro mesurés sont 0,8353 (ngram 1), 0,8904 (ngram 2)
et 0,9315 (ngram 3). Le modèle à 3 grammes est promu.
Après ajout du quatrième essai, son F1 vaut 0,9726 et il est promu.
Les scores de référence du guide (0,8445, 0,8368, 0,7693) concernent
un autre jeu et ne sont donc pas reproduits ici.

## T2 — Graphe du workflow

Le schéma suit les dépendances du fichier compilé.

```text
                    préparer
                   /   |   \
                  v    v    v
              essai 1  2    3  (4 ajouté en T4)
                   \   |   /
                    choisir
                    /     \
        F1 >= seuil         F1 < seuil
             v                  v
         promouvoir        signaler_refus
```

La compilation produit cinq lignes `image:` et deux lignes `condition:`.
Les entrées des essais dépendent des sorties de préparation. La sélection
collecte les résultats des essais, puis les branches dépendent de la sélection.

## T3 — Refus

Au seuil 0,85, le meilleur F1 initial (0,9315) entraîne une promotion.
Un essai supplémentaire au seuil 1,00 produit
`Refus : F1 = 0.9315, sous le seuil 1.00` et le pipeline termine avec succès.
Sans signal explicite, une exécution réussie peut masquer l’absence de nouveau
champion. Une alerte ou une métrique permet de surveiller les refus.

## T4 — Cache

| Lancement | Durée mesurée dans le conteneur | Étapes exécutées |
| --- | --- | --- |
| Premier, seuil 0,80 avec cache | 5,55 s | Préparation, trois essais, sélection, promotion |
| Deuxième, mêmes paramètres | 0,13 s | Résultats réutilisés |
| Troisième, ajout de ngram 4 | 2,78 s | Nouvel essai, sélection, promotion |

Les durées excluent le démarrage du conteneur et varient selon la machine.
Au troisième lancement, le meilleur F1 passe à 0,9726 sur ce jeu.

## T5 — Signalement du refus

```python
@dsl.component(base_image=IMAGE, install_kfp_package=False)
def signaler_refus(f1: float, seuil: float):
    print(f"Refus : F1 = {f1:.4f}, sous le seuil {seuil:.2f}")
```

Avec les quatre essais, le seuil 0,80 affiche
`Modèle promu (F1 = 0.9726)`. Le seuil 0,99 affiche
`Refus : F1 = 0.9726, sous le seuil 0.99`. Les deux exécutions réussissent
et une seule branche s’exécute à chaque lancement.

## Discussion — cinq questions

1. **Pourquoi préparer avant les essais ?** Tous les modèles reçoivent le même
   découpage stratifié, ce qui rend leurs scores comparables.
2. **Pourquoi ParallelFor ?** Il répète le composant pour chaque valeur.
   Le moteur peut distribuer les tâches sur un cluster. Le lanceur local KFP
   les exécute sans garantir leur parallélisme.
3. **Pourquoi le seuil ?** Il évite de remplacer un modèle si le meilleur score
   reste insuffisant. Un refus doit être visible dans les journaux et la supervision.
4. **Que réutilise le cache ?** Les sorties des tâches dont les entrées et la
   définition sont inchangées. Une nouvelle valeur déclenche son propre essai.
5. **Quelles limites ?** Le corpus est synthétique et contient des formulations
   répétées. Pour une promotion réelle, séparer validation et test final,
   vérifier les doublons et évaluer sur des avis représentatifs.

## Reproduire

Depuis `tp8/` avec Docker Desktop démarré, construire l’image avec
`docker build -t tp8-kfp .`. Exécuter ensuite
`docker run --rm -v "${PWD}:/app" -w /app tp8-kfp python lancer.py 0.80`.
Ajouter `--cache` pour réutiliser les sorties locales.
Pour compiler, utiliser la même commande avec `python pipeline.py`.
Les sorties locales, le journal et le YAML généré sont exclus de Git.
