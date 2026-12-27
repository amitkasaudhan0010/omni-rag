import math

from app.chunking.schemas import DocumentChunk

from app.embeddings.base import (
    BaseEmbeddingProvider,
)
from app.embeddings.cache import EmbeddingCache
from app.embeddings.config import EmbeddingConfig
from app.embeddings.schemas import EmbeddingRecord


class EmbeddingService:

    def __init__(
        self,
        provider: BaseEmbeddingProvider,
        config: EmbeddingConfig,
    ):

        self.provider = provider
        self.config = config
        self.cache = EmbeddingCache(config)

    def validate_vector(
        self,
        vector: list[float],
    ) -> None:

        if len(vector) != self.config.dimensions:
            raise ValueError(
                f"Invalid vector dimensions: {len(vector)}"
            )

        if not all(math.isfinite(v) for v in vector):
            raise ValueError("Vector contains invalid values")

    def embed_chunks(
        self,
        chunks: list[DocumentChunk],
    ) -> list[EmbeddingRecord]:

        if not chunks:
            return []

        # Parent chunks are stored for context expansion.
        # Only child and standard chunks are embedded.
        chunks = [
            chunk for chunk in chunks
            if chunk.chunk_role != "parent"
        ]

        if not chunks:
            return []

        records = []

        for start in range(
            0, len(chunks), self.config.batch_size
        ):

            batch = chunks[
                start:start + self.config.batch_size
            ]

            vectors = [None] * len(batch)
            missing_indices = []
            missing_texts = []

            for i, chunk in enumerate(batch):

                key = self.cache.make_key(
                    chunk.content,
                    chunk.tenant_id,
                )

                cached = self.cache.get(key)

                if cached is not None:
                    vectors[i] = cached
                else:
                    missing_indices.append(i)
                    missing_texts.append(chunk.content)

            if missing_texts:

                generated = self.provider.embed_documents(
                    missing_texts
                )

                if len(generated) != len(missing_indices):
                    raise ValueError(
                        "Embedding count mismatch"
                    )

                for i, vector in zip(
                    missing_indices, generated
                ):

                    self.validate_vector(vector)
                    vectors[i] = vector

                    chunk = batch[i]

                    key = self.cache.make_key(
                        chunk.content,
                        chunk.tenant_id,
                    )

                    self.cache.set(key, vector)

            for chunk, vector in zip(batch, vectors):

                if vector is None:
                    raise RuntimeError("Missing vector")

                self.validate_vector(vector)

                records.append(
                    EmbeddingRecord(
                        chunk_id=chunk.chunk_id,
                        document_id=chunk.document_id,
                        tenant_id=chunk.tenant_id,
                        model_name=self.config.model_name,
                        model_version=self.config.model_version,
                        provider=self.config.provider,
                        dimensions=len(vector),
                        vector=vector,
                        token_count=chunk.token_count,
                        metadata={
                            **chunk.metadata,
                            "filename": chunk.filename,
                            "page_number": chunk.page_number,
                            "section_heading": chunk.section_heading,
                            "element_type": chunk.element_type,
                            "chunk_role": chunk.chunk_role,
                            "parent_id": (
                                str(chunk.parent_id)
                                if chunk.parent_id else None
                            ),
                        },
                    )
                )

        return records

    def embed_query(self, query: str) -> list[float]:

        vector = self.provider.embed_query(query)

        self.validate_vector(vector)

        return vector