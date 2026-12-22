"""Contrôler les routes utilisées par l'interface RAG sur une API locale."""
import argparse
import os

import httpx


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default=os.getenv("RAG_API_URL", "http://127.0.0.1:8000"))
    parser.add_argument("--sans-llm", action="store_true", help="Vérifie les routes sans génération")
    args = parser.parse_args()
    checks: list[tuple[str, bool]] = []
    try:
        with httpx.Client(base_url=args.url, timeout=300) as client:
            stats = client.get("/v1/rag/stats")
            checks.append(("index disponible", stats.status_code == 200 and stats.json().get("chunks", 0) > 0))
            spec = client.get("/openapi.json")
            checks.append(("contrat OpenAPI", spec.status_code == 200 and
                           "/v1/rag/ask" in spec.json().get("paths", {})))
            checks.append(("question courte refusée", client.post(
                "/v1/rag/ask", json={"question": "ok"}).status_code == 422))
            if not args.sans_llm:
                reponse = client.post("/v1/rag/ask", json={"question": "Comment télécharger le modèle ?"})
                checks.append(("réponse RAG", reponse.status_code == 200 and "answer" in reponse.json()))
    except (httpx.HTTPError, ValueError) as exc:
        print(f"API indisponible : {exc}")
        return 1
    for nom, ok in checks:
        print(f"[{'OK' if ok else 'ÉCHEC'}] {nom}")
    print(f"Résultat : {sum(ok for _, ok in checks)}/{len(checks)} vérifications réussies")
    return int(not all(ok for _, ok in checks))


if __name__ == "__main__":
    raise SystemExit(main())
