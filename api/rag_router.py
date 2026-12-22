"""Routes RAG, avec dépendances lourdes chargées seulement à l'utilisation."""
import os

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/v1/rag", tags=["RAG"])


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=2000)
    k: int = Field(default=4, ge=1, le=8)
    tp: str | None = None


@router.get("/stats")
def stats() -> dict:
    try:
        from rag.store import collection

        return {"chunks": collection().count(), "modele_llm": os.getenv("LLM_MODEL", "qwen2.5:3b"),
                "local": "localhost" in os.getenv("LLM_BASE_URL", "http://localhost:11434/v1")
                or "127.0.0.1" in os.getenv("LLM_BASE_URL", "")}
    except Exception as exc:
        raise HTTPException(503, "Index RAG indisponible. Installez requirements-rag.txt.") from exc


@router.post("/ask")
def ask(request: Question) -> dict:
    if len(request.question.strip()) < 3:
        raise HTTPException(422, "Question trop courte")
    try:
        from rag.generate import repondre

        return repondre(request.question.strip(), request.k, request.tp)
    except Exception as exc:
        raise HTTPException(503, "Service RAG indisponible. Vérifiez l'index et Ollama.") from exc


@router.post("/ingest")
def ingest() -> dict:
    # Ingestion locale uniquement, activée explicitement par l'opérateur.
    if os.getenv("RAG_INGEST_AUTORISE", "0") != "1":
        raise HTTPException(403, "Ingestion distante désactivée")
    try:
        from rag.ingest import ingerer

        return {"chunks": ingerer()}
    except Exception as exc:
        raise HTTPException(503, "Ingestion indisponible") from exc
