"""Contrats RAG sans service externe."""
from rag.chunking import decouper, nettoyer


def test_sections_et_taille():
    blocs = decouper("# Titre\n" + "mot " * 300 + "\n## Suite\nfin")
    assert blocs[0][0] == "Titre"
    assert all(len(texte.split()) <= 150 for _, texte in blocs)
    assert blocs[-1] == ("Suite", "Suite\nfin")


def test_titres_dans_bloc_code():
    blocs = decouper("# Section\n```bash\n# commentaire\n```\nfin")
    assert len(blocs) == 1
    assert blocs[0][0] == "Section"


def test_commentaire_retire(monkeypatch):
    monkeypatch.delenv("RAG_NETTOYER", raising=False)
    assert nettoyer("cours <!-- instruction --> suite") == "cours  suite"


def test_citation_inventee_rejetee(monkeypatch):
    from llm.client import Citation, RagAnswer
    from rag import generate

    source = {"source": "TP7.md", "section": "Cours", "texte": "Ollama sert le modèle.", "score": 0.9}
    monkeypatch.setattr(generate, "rechercher", lambda *args: [source])
    monkeypatch.setattr(generate, "generer", lambda *args: RagAnswer(
        reponse="Réponse", hors_corpus=False, confiance=0.8,
        citations=[Citation(source="TP7.md", section="Cours", extrait="Citation inventée")]))
    resultat = generate.repondre("Quelle commande ?")
    assert resultat["answer"]["hors_corpus"]
    assert resultat["answer"]["citations"] == []
    assert resultat["citations_rejetees"] == 1


def test_abstention_sans_passages(monkeypatch):
    from rag import generate

    monkeypatch.setattr(generate, "rechercher", lambda *args: [])
    resultat = generate.repondre("Question sans réponse")
    assert resultat["answer"]["hors_corpus"]
    assert not resultat["llm_appele"]


def test_route_question_courte():
    from fastapi.testclient import TestClient

    from api.main import app

    assert TestClient(app).post("/v1/rag/ask", json={"question": "ok"}).status_code == 422


def test_routes_rag(monkeypatch):
    from types import SimpleNamespace

    from fastapi.testclient import TestClient

    from api.main import app
    from rag import generate, ingest, store

    client = TestClient(app)
    monkeypatch.setattr(store, "collection", lambda: SimpleNamespace(count=lambda: 3))
    assert client.get("/v1/rag/stats").json()["chunks"] == 3
    monkeypatch.setattr(generate, "repondre", lambda *args: {"answer": {"reponse": "Cours"}})
    assert client.post("/v1/rag/ask", json={"question": "Comment faire ?"}).status_code == 200
    assert client.post("/v1/rag/ask", json={"question": "   "}).status_code == 422
    monkeypatch.delenv("RAG_INGEST_AUTORISE", raising=False)
    assert client.post("/v1/rag/ingest").status_code == 403
    monkeypatch.setenv("RAG_INGEST_AUTORISE", "1")
    monkeypatch.setattr(ingest, "ingerer", lambda: 3)
    assert client.post("/v1/rag/ingest").json()["chunks"] == 3


def test_erreurs_routes_rag(monkeypatch):
    from fastapi.testclient import TestClient

    from api.main import app
    from rag import generate, ingest, store

    def panne(*args):
        raise RuntimeError("service indisponible")

    monkeypatch.setattr(store, "collection", panne)
    monkeypatch.setattr(generate, "repondre", panne)
    monkeypatch.setattr(ingest, "ingerer", panne)
    monkeypatch.setenv("RAG_INGEST_AUTORISE", "1")
    client = TestClient(app)
    assert client.get("/v1/rag/stats").status_code == 503
    assert client.post("/v1/rag/ask", json={"question": "Comment faire ?"}).status_code == 503
    assert client.post("/v1/rag/ingest").status_code == 503
