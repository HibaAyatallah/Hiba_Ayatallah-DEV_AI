"""Contrôle HTTP de l'API lancée localement."""
import argparse
import json
import urllib.request

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://127.0.0.1:8000")
    url = parser.parse_args().url.rstrip("/")
    with urllib.request.urlopen(url + "/health", timeout=10) as response:
        assert response.status == 200
    requete = urllib.request.Request(url + "/predict", data=json.dumps(
        {"text": "Livraison rapide, très satisfait"}).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(requete, timeout=10) as response:
        assert json.load(response)["label"] in {"POSITIVE", "NEGATIVE", "INDETERMINE"}
    with urllib.request.urlopen(url + "/openapi.json", timeout=10) as response:
        assert "/v1/rag/ask" in json.load(response)["paths"]
    invalide = urllib.request.Request(url + "/predict", data=b'{"text":"   "}',
                                      headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(invalide, timeout=10)
    except urllib.error.HTTPError as exc:
        assert exc.code == 422
    else:
        raise AssertionError("Le texte vide aurait dû être refusé")
    print("4/4 vérifications réussies")
