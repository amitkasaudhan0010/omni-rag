from openai import OpenAI

from app.embeddings.base import (
    BaseEmbeddingProvider,
)
from app.embeddings.config import EmbeddingConfig


class OpenAIEmbeddingProvider(
    BaseEmbeddingProvider
):

    def __init__(self, config: EmbeddingConfig):

        super().__init__(config)

        self.client = OpenAI()

    def embed_documents(
        self,
        texts: list[str],
    ) -> list[list[float]]:

        if not texts:
            return []

        vectors = []

        for i in range(
            0, len(texts), self.config.batch_size
        ):

            batch = texts[
                i:i + self.config.batch_size
            ]

            response = self.client.embeddings.create(
                model=self.config.model_name,
                input=batch,
                dimensions=self.config.dimensions,
            )

            ordered = sorted(
                response.data,
                key=lambda item: item.index,
            )

            vectors.extend(
                item.embedding for item in ordered
            )

        return vectors

    def embed_query(
        self,
        text: str,
    ) -> list[float]:

        if not text.strip():
            raise ValueError("Query cannot be empty")

        return self.embed_documents([text])[0]