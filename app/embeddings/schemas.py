from uuid import UUID

from pydantic import BaseModel, Field


class EmbeddingRecord(BaseModel):

    chunk_id: UUID

    document_id: UUID

    tenant_id: UUID

    model_name: str

    model_version: str

    provider: str

    dimensions: int

    vector: list[float]

    token_count: int

    metadata: dict = Field(
        default_factory=dict
    )