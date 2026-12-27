from abc import ABC, abstractmethod

from app.embeddings.config import EmbeddingConfig


class BaseEmbeddingProvider(ABC):

    def __init__(self, config: EmbeddingConfig):

        self.config = config

    @abstractmethod
    def embed_documents(
        self,
        texts: list[str],
    ) -> list[list[float]]:
        pass

    @abstractmethod
    def embed_query(
        self,
        text: str,
    ) -> list[float]:
        pass