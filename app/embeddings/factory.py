from app.embeddings.base import (
    BaseEmbeddingProvider,
)
from app.embeddings.config import EmbeddingConfig


def create_embedding_provider(
    config: EmbeddingConfig,
) -> BaseEmbeddingProvider:

    if config.provider == "local":

        from app.embeddings.providers.local import (
            LocalEmbeddingProvider,
        )

        return LocalEmbeddingProvider(config)

    if config.provider == "openai":

        from app.embeddings.providers.openai import (
            OpenAIEmbeddingProvider,
        )

        return OpenAIEmbeddingProvider(config)

    raise ValueError(
        f"Unsupported provider: {config.provider}"
    )