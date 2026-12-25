from app.embeddings import EmbeddingService


def main():
    print("Initializing EmbeddingService...")
    service = EmbeddingService(provider="local")

    texts = [
        "OmniRAG is an enterprise multimodal retrieval-augmented generation platform.",
        "Sentence transformers provide fast and efficient vector embeddings."
    ]

    print("Generating embeddings...")
    response = service.embed(texts)

    print("Embeddings generated successfully!")
    print("Provider:", response.provider)
    print("Model:", response.model_name)
    print("Dimension:", response.dimension)
    print("Count:", len(response.embeddings))


if __name__ == "__main__":
    main()
