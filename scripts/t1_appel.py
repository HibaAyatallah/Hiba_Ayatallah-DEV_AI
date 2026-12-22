"""Mesurer un appel au modèle local."""
import os
import time

from dotenv import load_dotenv
from openai import OpenAI

if __name__ == "__main__":
    load_dotenv()
    client = OpenAI(base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
                    api_key=os.getenv("LLM_API_KEY", "ollama"),
                    timeout=float(os.getenv("LLM_TIMEOUT", "120")))
    debut = time.perf_counter()
    r = client.chat.completions.create(model=os.getenv("LLM_MODEL", "qwen2.5:3b"),
                                       messages=[{"role": "user", "content": "Qu'est-ce qu'une API ?"}],
                                       temperature=0, max_tokens=128)
    print(r.choices[0].message.content)
    print(f"Latence : {time.perf_counter() - debut:.1f} s, tokens : {r.usage}")
