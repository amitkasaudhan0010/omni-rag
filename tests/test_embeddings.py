from uuid import uuid4

import pytest

from app.chunking.schemas import DocumentChunk

from app.embeddings.base import BaseEmbeddingProvider
from app.embeddings.config import EmbeddingConfig
from app.embeddings.service import EmbeddingService
from app.embeddings.similarity import cosine_similarity


class FakeEmbeddingProvider(BaseEmbeddingProvider):

    def __init__(self, config):

        super().__init__(config)

        self.calls = 0

    def embed_documents(self, texts):

        self.calls += 1

        return [
            [1.0, 0.0, 0.0]
            for _ in texts
        ]

    def embed_query(self, text):

        return [1.0, 0.0, 0.0]


@pytest.fixture
def config():

    return EmbeddingConfig(
        dimensions=3,
        model_name="fake-model",
        batch_size=2,
    )


@pytest.fixture
def chunk():

    return DocumentChunk(
        document_id=uuid4(),
        tenant_id=uuid4(),
        filename="policy.txt",
        content="Employees receive paid leave.",
        chunk_index=0,
        token_count=5,
        strategy="recursive",
    )


def test_embed_chunk(config, chunk):

    provider = FakeEmbeddingProvider(config)
    service = EmbeddingService(provider, config)

    records = service.embed_chunks([chunk])

    assert len(records) == 1
    assert records[0].chunk_id == chunk.chunk_id
    assert records[0].tenant_id == chunk.tenant_id
    assert records[0].dimensions == 3


def test_embedding_cache(config, chunk):

    provider = FakeEmbeddingProvider(config)
    service = EmbeddingService(provider, config)

    service.embed_chunks([chunk])
    service.embed_chunks([chunk])

    assert provider.calls == 1


def test_empty_chunks(config):

    provider = FakeEmbeddingProvider(config)
    service = EmbeddingService(provider, config)

    assert service.embed_chunks([]) == []
    assert provider.calls == 0


def test_query_embedding(config):

    provider = FakeEmbeddingProvider(config)
    service = EmbeddingService(provider, config)

    vector = service.embed_query("Leave policy")

    assert len(vector) == 3


def test_cosine_similarity():

    score = cosine_similarity(
        [1.0, 0.0],
        [1.0, 0.0],
    )

    assert score == pytest.approx(1.0)


def test_parent_chunks_not_embedded(config, chunk):

    provider = FakeEmbeddingProvider(config)
    service = EmbeddingService(provider, config)

    parent = chunk.model_copy(
        update={"chunk_role": "parent"}
    )

    assert service.embed_chunks([parent]) == []


def test_cache_is_tenant_scoped(config, chunk):

    provider = FakeEmbeddingProvider(config)
    service = EmbeddingService(provider, config)

    other_tenant = chunk.model_copy(
        update={"tenant_id": uuid4()}
    )

    service.embed_chunks([chunk])
    service.embed_chunks([other_tenant])

    assert provider.calls == 2