from abc import ABC, abstractmethod
from app.embeddings.schemas import EmbeddingResponse


class BaseEmbeddingProvider(ABC):

    def __init__(self, config=None):
        self.config = config

    def embed(self, texts: list[str], model_name: str | None = None) -> EmbeddingResponse:
        vectors = self.embed_documents(texts)
        model = model_name or getattr(self.config, "model_name", "local")
        return EmbeddingResponse(
            embeddings=vectors,
            model_name=model,
            dimension=len(vectors[0]) if vectors else 0,
            provider="local"
        )

    async def aembed(self, texts: list[str], model_name: str | None = None) -> EmbeddingResponse:
        return self.embed(texts, model_name)

    def embed_query(self, text: str) -> list[float]:
        response = self.embed([text])
        return response.embeddings[0]

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        response = self.embed(texts)
        return response.embeddings
