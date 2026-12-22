"""Diagnostic des prérequis locaux du TP7."""
import importlib.util
import json
import os
import shutil
import sys
import urllib.request


def main() -> int:
    checks = [("Python >= 3.11", sys.version_info >= (3, 11))]
    for module in ("openai", "dotenv", "pydantic", "sentence_transformers", "chromadb", "torch"):
        checks.append((module, importlib.util.find_spec(module) is not None))
    try:
        with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=3) as response:
            modeles = [m["name"] for m in json.load(response).get("models", [])]
    except OSError:
        modeles = []
    checks.extend([("Ollama", bool(modeles)), ("modèle qwen ou repli", any(
        m.startswith(("qwen2.5:3b", "llama3.2:1b")) for m in modeles)),
        ("disque disponible (6 Go)", shutil.disk_usage(os.getcwd()).free >= 6 * 1024**3)])
    generation = False
    if modeles:
        try:
            modele = os.getenv("LLM_MODEL", "qwen2.5:3b")
            donnees = json.dumps({"model": modele, "messages": [{"role": "user",
                "content": 'Réponds en JSON avec une clé "ok" valant true.'}],
                "response_format": {"type": "json_object"}, "stream": False}).encode()
            requete = urllib.request.Request("http://localhost:11434/v1/chat/completions",
                                             data=donnees, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(requete, timeout=120) as response:
                contenu = json.load(response)["choices"][0]["message"]["content"]
                generation = isinstance(json.loads(contenu), dict)
        except (OSError, ValueError, KeyError, IndexError):
            pass
    checks.append(("génération JSON locale", generation))
    dimension = False
    if importlib.util.find_spec("sentence_transformers"):
        try:
            from sentence_transformers import SentenceTransformer

            modele_emb = SentenceTransformer(os.getenv("EMB_MODEL",
                "ibm-granite/granite-embedding-107m-multilingual"), local_files_only=True)
            dimension = modele_emb.encode(["test"]).shape[1] == 384
        except (OSError, ValueError, RuntimeError):
            pass
    checks.append(("embedding local de dimension 384", dimension))
    for nom, ok in checks:
        print(f"[{'OK' if ok else 'ÉCHEC'}] {nom}")
    print(f"{sum(ok for _, ok in checks)}/{len(checks)} vérifications réussies")
    return int(not all(ok for _, ok in checks))


if __name__ == "__main__":
    raise SystemExit(main())
