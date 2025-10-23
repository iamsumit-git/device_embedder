import requests
resp = requests.post("http://localhost:11434/api/embeddings", json={"model":"nomic-embed-text","prompt":"test"})
print(len(resp.json()["embedding"]))
