import pytest
from app.embeddings import EmbeddingService


def test_local_embeddings():
    service = EmbeddingService(provider="local")
    texts = ["Test text for embedding generation."]
    response = service.embed(texts)

    assert response is not None
    assert len(response.embeddings) == 1
    assert response.dimension > 0
    assert response.provider == "local"
