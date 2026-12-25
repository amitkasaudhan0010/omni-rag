from pydantic_settings import BaseSettings, SettingsConfigDict


class EmbeddingConfig(BaseSettings):
    EMBEDDING_PROVIDER: str = "local"
    LOCAL_EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"
    OPENAI_API_KEY: str | None = None
    EMBEDDING_BATCH_SIZE: int = 32

    dimensions: int = 384
    model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
    batch_size: int = 32

    @property
    def provider(self) -> str:
        return self.EMBEDDING_PROVIDER

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


embedding_config = EmbeddingConfig()
