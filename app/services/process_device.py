import json
import logging
import os
from app.db import get_conn
from app.chunker import chunk_text
from app.embedder_ollama import get_embeddings_batch

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def insert_embeddings(device_name: str, start_idx: int, chunks: list, embeddings: list):
    conn = get_conn()
    try:
        cur = conn.cursor()
        for i, (chunk_text, vector) in enumerate(zip(chunks, embeddings)):
            cur.execute(
                """
                INSERT INTO device_embeddings (device_name, chunk_id, content, embedding)
                VALUES (%s, %s, %s, %s)
                """,
                (device_name, start_idx + i + 1, chunk_text, vector)
            )
        conn.commit()
    finally:
        cur.close()
        conn.close()

def process_device_file(json_path: str, device_name: str):
    logging.info(f"Processing {device_name} from {json_path}")

    try:
        # Read and flatten JSON
        with open(json_path, "r") as f:
            data = json.load(f)
        text_data = json.dumps(data, indent=2)
        logging.info(f"JSON length: {len(text_data)} characters")

        # Chunk text
        chunks = chunk_text(text_data)
        logging.info(f"Created {len(chunks)} chunks for {device_name}")

        # Generate embeddings and insert in small batches
        batch_size = 10  # You can make this configurable
        for i in range(0, len(chunks), batch_size):
            batch = chunks[i:i + batch_size]
            embeddings = get_embeddings_batch(batch)
            insert_embeddings(device_name, i, batch, embeddings)
            logging.info(f"Inserted batch {i//batch_size + 1} ({len(batch)} chunks)")

        logging.info(f"✅ Completed {device_name}")
    finally:
        # Clean up the temporary file
        if os.path.exists(json_path):
            os.remove(json_path)