from typing import Any, Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class DocumentChunk(BaseModel):

    chunk_id: UUID = Field(default_factory=uuid4)

    document_id: UUID
    tenant_id: UUID

    filename: str

    content: str

    chunk_index: int

    token_count: int

    element_id: str | None = None

    element_type: str = "text"

    page_number: int | None = None

    section_heading: str | None = None

    strategy: str

    chunk_role: Literal[
        "standard", "parent", "child"
    ] = "standard"

    parent_id: UUID | None = None

    metadata: dict[str, Any] = Field(
        default_factory=dict
    )