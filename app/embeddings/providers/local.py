from sentence_transformers import SentenceTransformer
from app.embeddings.base import BaseEmbeddingProvider
from app.embeddings.schemas import EmbeddingResponse
from app.embeddings.config import embedding_config


class LocalEmbeddingProvider(BaseEmbeddingProvider):

    def __init__(self, model_name_or_config = None):
        if hasattr(model_name_or_config, "LOCAL_EMBEDDING_MODEL"):
            self.model_name = model_name_or_config.LOCAL_EMBEDDING_MODEL
        elif isinstance(model_name_or_config, str):
            self.model_name = model_name_or_config
        else:
            self.model_name = embedding_config.LOCAL_EMBEDDING_MODEL
        self._model = None

    @property
    def model(self):
        if self._model is None:
            self._model = SentenceTransformer(self.model_name)
        return self._model

    def embed(self, texts: list[str], model_name: str | None = None) -> EmbeddingResponse:
        active_model = self.model
        embeddings = active_model.encode(texts, convert_to_numpy=True).tolist()
        dimension = len(embeddings[0]) if embeddings else 0

        return EmbeddingResponse(
            embeddings=embeddings,
            model_name=self.model_name,
            dimension=dimension,
            provider="local"
        )

    async def aembed(self, texts: list[str], model_name: str | None = None) -> EmbeddingResponse:
        return self.embed(texts, model_name)
