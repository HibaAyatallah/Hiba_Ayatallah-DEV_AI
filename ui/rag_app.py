"""Interface locale pour interroger le cours et gérer son corpus."""
import subprocess
import sys
from pathlib import Path

import streamlit as st

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))

from dashboard.commun import (  # noqa: E402
    ErreurService,
    bandeau_etat,
    etat_rag,
    poser_question,
    url_rag,
)

st.set_page_config(page_title="Assistant du cours")
st.title("Assistant RAG du cours")
url = url_rag()
etat = etat_rag(url)
bandeau_etat("API RAG", url, etat)
interroger, corpus = st.tabs(["Interroger", "Corpus"])

with interroger:
    with st.form("question"):
        question = st.text_area("Question sur le cours")
        envoyer = st.form_submit_button("Interroger", disabled=not etat.ok)
    if envoyer:
        if len(question.strip()) < 3:
            st.warning("La question doit contenir au moins 3 caractères.")
        else:
            try:
                with st.spinner("Recherche et génération en cours…"):
                    resultat = poser_question(url, {"question": question.strip()})
            except ErreurService as exc:
                st.error(str(exc))
            else:
                answer = resultat["answer"]
                (st.warning if answer["hors_corpus"] else st.success)(answer["reponse"])
                colonnes = st.columns(4)
                for colonne, titre, valeur in zip(colonnes,
                    ["Abstention", "Modèle appelé", "Citations rejetées", "Latence"],
                    [answer["hors_corpus"], resultat["llm_appele"], resultat["citations_rejetees"],
                     f"{resultat['latence_s']} s"], strict=True):
                    colonne.metric(titre, str(valeur))
                for citation in answer["citations"]:
                    st.write(citation["source"], citation["section"])
                    st.code(citation["extrait"])
                st.dataframe(resultat["sources"], hide_index=True)
                with st.expander("JSON complet"):
                    st.json(resultat)

with corpus:
    st.warning("Gestion locale du corpus. Après indexation, redémarrez l’API.")
    dossier = RACINE / "data" / "corpus"
    dossier.mkdir(parents=True, exist_ok=True)
    fichiers = sorted(dossier.glob("*.md"))
    st.write([p.name for p in fichiers])
    ajout = st.file_uploader("Document Markdown", type=["md"])
    if st.button("Ajouter et indexer", disabled=ajout is None) and ajout is not None:
        nom = Path(ajout.name).name
        cible = dossier / nom
        if cible.exists():
            st.error("Ce document existe déjà.")
        else:
            cible.write_text(ajout.getvalue().decode("utf-8-sig"), encoding="utf-8")
            indexation = subprocess.run([sys.executable, "-m", "rag.ingest"], cwd=RACINE,
                                      capture_output=True, text=True, timeout=600, check=False)
            if indexation.returncode:
                cible.unlink()
                st.error("Indexation échouée. Vérifiez les dépendances RAG.")
            else:
                st.success("Document ajouté. Redémarrez l’API.")
    if fichiers:
        choisi = st.selectbox("Document à retirer", [p.name for p in fichiers])
        confirmer = st.checkbox("Confirmer le retrait du document")
        if st.button("Retirer et reconstruire", disabled=not confirmer):
            (dossier / choisi).unlink()
            reconstruction = subprocess.run([sys.executable, "-m", "rag.ingest", "--vider"], cwd=RACINE,
                                      capture_output=True, text=True, timeout=600, check=False)
            if reconstruction.returncode:
                st.error("Reconstruction échouée. Relancez python -m rag.ingest --vider.")
            else:
                st.success("Document retiré. Redémarrez l’API.")
