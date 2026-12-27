from uuid import UUID
from pydantic import BaseModel, Field


class RetrievalRequest(BaseModel):
    query: str = Field(min_length=1, max_length=4000)

    top_k: int = Field(default=5, ge=1, le=50)

    document_ids: list[UUID] | None = None

    min_similarity: float = Field(
        default=0.0,
        ge=-1.0,
        le=1.0,
    )


class RetrievalResult(BaseModel):
    chunk_id: UUID
    document_id: UUID
    content: str
    similarity: float

    filename: str | None = None
    page_number: int | None = None

    parent_content: str | None = None
    metadata: dict = Field(default_factory=dict)


class RetrievalResponse(BaseModel):
    query: str
    results: list[RetrievalResult]
    count: int