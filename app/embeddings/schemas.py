from typing import Any, Literal
from uuid import UUID
from pydantic import BaseModel, Field

EmbeddingProviderType = Literal["local", "openai"]


class EmbeddingRequest(BaseModel):
    texts: list[str]
    model_name: str | None = None


class EmbeddingResponse(BaseModel):
    embeddings: list[list[float]]
    model_name: str
    dimension: int
    provider: EmbeddingProviderType
    usage: dict[str, Any] = Field(default_factory=dict)
