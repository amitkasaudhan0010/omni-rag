import openai
from app.embeddings.base import BaseEmbeddingProvider
from app.embeddings.schemas import EmbeddingResponse
from app.embeddings.config import embedding_config


class OpenAIEmbeddingProvider(BaseEmbeddingProvider):

    def __init__(self, model_name: str = embedding_config.OPENAI_EMBEDDING_MODEL, api_key: str | None = embedding_config.OPENAI_API_KEY):
        self.model_name = model_name
        self.client = openai.OpenAI(api_key=api_key)
        self.aclient = openai.AsyncOpenAI(api_key=api_key)

    def embed(self, texts: list[str], model_name: str | None = None) -> EmbeddingResponse:
        model = model_name or self.model_name
        response = self.client.embeddings.create(input=texts, model=model)
        embeddings = [item.embedding for item in response.data]
        dimension = len(embeddings[0]) if embeddings else 0

        return EmbeddingResponse(
            embeddings=embeddings,
            model_name=model,
            dimension=dimension,
            provider="openai",
            usage={"total_tokens": response.usage.total_tokens}
        )

    async def aembed(self, texts: list[str], model_name: str | None = None) -> EmbeddingResponse:
        model = model_name or self.model_name
        response = await self.aclient.embeddings.create(input=texts, model=model)
        embeddings = [item.embedding for item in response.data]
        dimension = len(embeddings[0]) if embeddings else 0

        return EmbeddingResponse(
            embeddings=embeddings,
            model_name=model,
            dimension=dimension,
            provider="openai",
            usage={"total_tokens": response.usage.total_tokens}
        )
