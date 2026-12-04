
from sentence_transformers import SentenceTransformer


MODEL_NAME = "BAAI/bge-small-en-v1.5"

model = SentenceTransformer(MODEL_NAME)


def generate_embeddings(texts):

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    return embeddings.tolist()


def generate_query_embedding(query):

    query = "Represent this sentence for searching relevant passages: " + query

    embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    return embedding.tolist()
