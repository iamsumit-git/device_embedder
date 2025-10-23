CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS device_embeddings (
  id SERIAL PRIMARY KEY,
  device_name TEXT NOT NULL,
  chunk_id INT NOT NULL,
  content TEXT,
  embedding vector(1536),
  created_at TIMESTAMP DEFAULT NOW()
);
