import os
import requests
from tenacity import retry, stop_after_attempt, wait_fixed
from typing import List

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")

@retry(stop=stop_after_attempt(3), wait=wait_fixed(3))
def get_embeddings_batch(texts: List[str]) -> List[List[float]]:
    """
    Generate embeddings from local Ollama model for a batch of texts.
    """
    vectors = []
    for text in texts:
        resp = requests.post(
            f"{OLLAMA_URL}/api/embeddings",
            json={"model": EMBED_MODEL, "prompt": text}
        )
        if resp.status_code != 200:
            raise Exception(f"Ollama error: {resp.text}")
        vectors.append(resp.json()["embedding"])
    return vectors
