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


class VectorRecord(BaseModel):
    chunk_id: UUID
    tenant_id: UUID
    dimensions: int
    vector: list[float]
    content: str
    metadata: dict[str, Any] = Field(default_factory=dict)
