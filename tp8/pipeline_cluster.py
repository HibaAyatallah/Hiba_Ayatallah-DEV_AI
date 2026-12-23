"""Pipeline Kubeflow du TP8 : préparation, essais, sélection et promotion."""
from typing import List

from kfp import compiler, dsl

IMAGE = "tp8-kfp:cluster"


@dsl.component(base_image=IMAGE, install_kfp_package=False)
def preparer(source: str, train: dsl.Output[dsl.Dataset], test: dsl.Output[dsl.Dataset]):
    import os

    import pandas as pd
    from sklearn.model_selection import train_test_split

    df = pd.read_csv(source)[["text", "label"]].dropna()
    df["text"] = df["text"].str.split().str.join(" ")
    df = df[df["text"] != ""].drop_duplicates(subset=["text"])
    train_df, test_df = train_test_split(
        df, test_size=0.25, random_state=42, stratify=df["label"]
    )
    for frame, path in ((train_df, train.path), (test_df, test.path)):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        frame.to_csv(path, index=False)
    print(f"train : {len(train_df)} avis, test : {len(test_df)} avis")


@dsl.component(base_image=IMAGE, install_kfp_package=False)
def entrainer(
    train: dsl.Input[dsl.Dataset],
    test: dsl.Input[dsl.Dataset],
    ngram_max: int,
    modele: dsl.Output[dsl.Model],
    metriques: dsl.Output[dsl.Metrics],
) -> float:
    import json
    import os

    import joblib
    import pandas as pd
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import f1_score
    from sklearn.pipeline import make_pipeline

    tr, te = pd.read_csv(train.path), pd.read_csv(test.path)
    model = make_pipeline(
        TfidfVectorizer(ngram_range=(1, ngram_max), min_df=2),
        LogisticRegression(max_iter=1000, random_state=42),
    )
    model.fit(tr.text, tr.label)
    score = float(f1_score(te.label, model.predict(te.text), average="macro"))
    os.makedirs(os.path.dirname(modele.path), exist_ok=True)
    joblib.dump(model, modele.path)
    metriques.log_metric("f1_macro", score)
    with open(metriques.path, "w", encoding="utf-8") as fichier:
        json.dump({"f1_macro": score}, fichier)
    print(f"ngram_max = {ngram_max} : F1 macro = {score:.4f}")
    return score


@dsl.component(base_image=IMAGE, install_kfp_package=False)
def choisir(
    scores: List[float], modeles: dsl.Input[List[dsl.Model]],
    meilleur: dsl.Output[dsl.Model],
) -> float:
    import os
    import shutil

    index = max(range(len(scores)), key=lambda i: scores[i])
    os.makedirs(os.path.dirname(meilleur.path), exist_ok=True)
    shutil.copyfile(modeles[index].path, meilleur.path)
    print(f"Meilleur F1 : {scores[index]:.4f}")
    return scores[index]


@dsl.component(base_image=IMAGE, install_kfp_package=False)
def promouvoir(f1: float, seuil: float, meilleur: dsl.Input[dsl.Model],
              champion: dsl.Output[dsl.Model]):
    import os
    import shutil

    os.makedirs(os.path.dirname(champion.path), exist_ok=True)
    shutil.copyfile(meilleur.path, champion.path)
    print(f"Modèle promu (F1 = {f1:.4f})")


@dsl.component(base_image=IMAGE, install_kfp_package=False)
def signaler_refus(f1: float, seuil: float):
    print(f"Refus : F1 = {f1:.4f}, sous le seuil {seuil:.2f}")


@dsl.pipeline(name="sentiment-tp8")
def pipeline_sentiment(source: str = "/donnees/demo_reviews.csv", seuil: float = 0.80):
    preparation = preparer(source=source)
    with dsl.ParallelFor([1, 2, 3, 4]) as n:
        essai = entrainer(train=preparation.outputs["train"],
                          test=preparation.outputs["test"], ngram_max=n)
    selection = choisir(scores=dsl.Collected(essai.outputs["Output"]),
                        modeles=dsl.Collected(essai.outputs["modele"]))
    with dsl.If(selection.outputs["Output"] >= seuil):
        promouvoir(f1=selection.outputs["Output"], seuil=seuil,
                    meilleur=selection.outputs["meilleur"])
    with dsl.Else():
        signaler_refus(f1=selection.outputs["Output"], seuil=seuil)


if __name__ == "__main__":
    compiler.Compiler().compile(pipeline_sentiment, "pipeline_cluster.yaml")
