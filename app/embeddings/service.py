from app.embeddings.config import embedding_config
from app.embeddings.providers.local import LocalEmbeddingProvider
from app.embeddings.providers.openai import OpenAIEmbeddingProvider
from app.embeddings.cache import EmbeddingCache
from app.embeddings.schemas import EmbeddingResponse


class EmbeddingService:

    def __init__(self, provider: str = embedding_config.EMBEDDING_PROVIDER):
        self.provider_type = provider
        if provider == "local":
            self.provider = LocalEmbeddingProvider()
        elif provider == "openai":
            self.provider = OpenAIEmbeddingProvider()
        else:
            raise ValueError(f"Unknown embedding provider: {provider}")
        self.cache = EmbeddingCache()

    def embed(self, texts: list[str]) -> EmbeddingResponse:
        return self.provider.embed(texts)

    async def aembed(self, texts: list[str]) -> EmbeddingResponse:
        return await self.provider.aembed(texts)
