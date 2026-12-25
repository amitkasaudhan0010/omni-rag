from app.embeddings.base import BaseEmbeddingProvider
from app.embeddings.config import embedding_config, EmbeddingConfig
from app.embeddings.providers.local import LocalEmbeddingProvider
from app.embeddings.providers.openai import OpenAIEmbeddingProvider
from app.embeddings.cache import EmbeddingCache
from app.embeddings.schemas import EmbeddingResponse, VectorRecord


class EmbeddingService:

    def __init__(self, provider: BaseEmbeddingProvider | str | None = None, config: EmbeddingConfig | None = None):
        self.config = config or embedding_config

        if isinstance(provider, BaseEmbeddingProvider):
            self.provider = provider
        elif isinstance(provider, str):
            if provider == "local":
                self.provider = LocalEmbeddingProvider(self.config)
            elif provider == "openai":
                self.provider = OpenAIEmbeddingProvider(self.config)
            else:
                raise ValueError(f"Unknown embedding provider: {provider}")
        elif provider is None:
            self.provider = LocalEmbeddingProvider(self.config)
        else:
            self.provider = provider

        self._tenant_cache: dict[tuple, list[float]] = {}

    def embed(self, texts: list[str]) -> EmbeddingResponse:
        return self.provider.embed(texts)

    async def aembed(self, texts: list[str]) -> EmbeddingResponse:
        return await self.provider.aembed(texts)

    def embed_query(self, text: str) -> list[float]:
        return self.provider.embed_query(text)

    def embed_chunks(self, chunks: list) -> list[VectorRecord]:
        if not chunks:
            return []

        # Filter out parent chunks
        valid_chunks = [
            c for c in chunks
            if getattr(c, "chunk_role", getattr(getattr(c, "metadata", None), "chunk_role", "chunk")) != "parent"
        ]

        if not valid_chunks:
            return []

        to_embed = []
        uncached_indices = []
        vectors = [None] * len(valid_chunks)

        for idx, chunk in enumerate(valid_chunks):
            cache_key = (chunk.tenant_id, chunk.content)
            if cache_key in self._tenant_cache:
                vectors[idx] = self._tenant_cache[cache_key]
            else:
                to_embed.append(chunk.content)
                uncached_indices.append(idx)

        if to_embed:
            new_vectors = self.provider.embed_documents(to_embed)
            for idx, vec in zip(uncached_indices, new_vectors):
                vectors[idx] = vec
                cache_key = (valid_chunks[idx].tenant_id, valid_chunks[idx].content)
                self._tenant_cache[cache_key] = vec

        records = []
        for chunk, vec in zip(valid_chunks, vectors):
            meta = {}
            if hasattr(chunk, "metadata") and hasattr(chunk.metadata, "model_dump"):
                meta = chunk.metadata.model_dump()
            records.append(
                VectorRecord(
                    chunk_id=chunk.chunk_id,
                    tenant_id=chunk.tenant_id,
                    dimensions=len(vec),
                    vector=vec,
                    content=chunk.content,
                    metadata=meta
                )
            )

        return records
