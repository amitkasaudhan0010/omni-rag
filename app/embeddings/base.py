from abc import ABC, abstractmethod
from app.embeddings.schemas import EmbeddingResponse


class BaseEmbeddingProvider(ABC):

    @abstractmethod
    def embed(self, texts: list[str], model_name: str | None = None) -> EmbeddingResponse:
        raise NotImplementedError

    @abstractmethod
    async def aembed(self, texts: list[str], model_name: str | None = None) -> EmbeddingResponse:
        raise NotImplementedError
