from app.embeddings.config import EmbeddingConfig
from app.embeddings.factory import (
    create_embedding_provider,
)
from app.embeddings.similarity import cosine_similarity


def main():

    config = EmbeddingConfig()

    provider = create_embedding_provider(config)

    texts = [
        "Employees receive 24 days of paid annual leave.",
        "The company provides vacation days to staff.",
        "The server uses a 2 TB storage drive.",
        "Employees can work remotely from home.",
    ]

    query = "How many vacation days can employees take?"

    query_vector = provider.embed_query(query)

    document_vectors = provider.embed_documents(texts)

    results = []

    for text, vector in zip(texts, document_vectors):

        score = cosine_similarity(
            query_vector,
            vector,
        )

        results.append((text, score))

    results.sort(
        key=lambda item: item[1],
        reverse=True,
    )

    for text, score in results:

        print(f"{score:.4f} | {text}")


if __name__ == "__main__":
    main()