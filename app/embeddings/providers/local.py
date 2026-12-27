from sentence_transformers import SentenceTransformer

from app.embeddings.base import (
    BaseEmbeddingProvider,
)
from app.embeddings.config import EmbeddingConfig


class LocalEmbeddingProvider(
    BaseEmbeddingProvider
):

    def __init__(self, config: EmbeddingConfig):

        super().__init__(config)

        self.model = SentenceTransformer(
            config.model_name,
            device=config.device,
        )

        actual_dimensions = (
            self.model.get_sentence_embedding_dimension()
        )

        if actual_dimensions != config.dimensions:
            raise ValueError(
                f"Expected {config.dimensions} dimensions, "
                f"but model returns {actual_dimensions}"
            )

    def embed_documents(
        self,
        texts: list[str],
    ) -> list[list[float]]:

        if not texts:
            return []

        vectors = self.model.encode(
            texts,
            batch_size=self.config.batch_size,
            normalize_embeddings=self.config.normalize,
            convert_to_numpy=True,
            show_progress_bar=False,
        )

        return vectors.tolist()

    def embed_query(
        self,
        text: str,
    ) -> list[float]:

        if not text.strip():
            raise ValueError("Query cannot be empty")

        # BGE retrieval instruction for English queries.
        if self.config.model_name == (
            "BAAI/bge-small-en-v1.5"
        ):
            text = (
                "Represent this sentence for searching "
                "relevant passages: " + text
            )

        return self.embed_documents([text])[0]