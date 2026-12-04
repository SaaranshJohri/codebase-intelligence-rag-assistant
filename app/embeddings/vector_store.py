
from pathlib import Path
from uuid import uuid4

from qdrant_client import QdrantClient, models

from app.embeddings.embedding_model import (
    generate_embeddings,
    generate_query_embedding
)


VECTOR_DB_PATH = "data/qdrant"

COLLECTION_NAME = "codebase"

client = QdrantClient(path=VECTOR_DB_PATH)


def initialize_collection():

    if client.collection_exists(COLLECTION_NAME):
        return

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            size=384,
            distance=models.Distance.COSINE
        )
    )


def store_code_chunks(chunks):

    if not chunks:
        return

    initialize_collection()

    texts = []

    for chunk in chunks:

        text = (
            f"File: {chunk['file_path']}\n"
            f"Type: {chunk['type']}\n"
            f"Name: {chunk['name']}\n"
            f"Code:\n{chunk['source']}"
        )

        texts.append(text)

    embeddings = generate_embeddings(texts)

    points = []

    for chunk, embedding in zip(chunks, embeddings):

        points.append(
            models.PointStruct(
                id=str(uuid4()),
                vector=embedding,
                payload={
                    "file_path": chunk["file_path"],
                    "type": chunk["type"],
                    "name": chunk["name"],
                    "start_line": chunk["start_line"],
                    "end_line": chunk["end_line"],
                    "source": chunk["source"]
                }
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(f"Stored {len(points)} code chunks!")


def search_code(query, limit=5):

    query_vector = generate_query_embedding(query)

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit
    ).points

    retrieved_chunks = []

    for result in results:

        retrieved_chunks.append({
            "score": result.score,
            **result.payload
        })

    return retrieved_chunks

def close_vector_store():
    client.close()