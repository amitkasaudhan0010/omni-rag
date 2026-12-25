from typing import Any
from uuid import UUID
from pydantic import BaseModel, Field


class VectorPayload(BaseModel):
    document_id: UUID
    tenant_id: UUID
    chunk_id: UUID
    content: str
    page_number: int | None = None
    section_heading: str | None = None
    extra: dict[str, Any] = Field(default_factory=dict)


class PointInsert(BaseModel):
    id: UUID
    vector: list[float]
    payload: VectorPayload


class SearchQuery(BaseModel):
    tenant_id: UUID
    query_vector: list[float]
    limit: int = 5
    score_threshold: float | None = None
    filter_document_id: UUID | None = None


class SearchResult(BaseModel):
    id: UUID
    score: float
    payload: VectorPayload
