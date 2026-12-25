from typing import Any, Literal
from uuid import UUID, uuid4
from pydantic import BaseModel, Field

ChunkingStrategyType = Literal["recursive", "parent_child", "semantic"]


class ChunkMetadata(BaseModel):
    document_id: UUID
    tenant_id: UUID
    filename: str
    page_number: int | None = None
    section_heading: str | None = None
    chunk_index: int
    parent_chunk_id: UUID | None = None
    chunk_role: Literal["parent", "child", "chunk"] = "chunk"
    extra: dict[str, Any] = Field(default_factory=dict)


class Chunk(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    content: str
    token_count: int
    metadata: ChunkMetadata

    @property
    def document_id(self) -> UUID:
        return self.metadata.document_id

    @property
    def tenant_id(self) -> UUID:
        return self.metadata.tenant_id

    @property
    def page_number(self) -> int | None:
        return self.metadata.page_number

    @property
    def section_heading(self) -> str | None:
        return self.metadata.section_heading

    @property
    def chunk_id(self) -> UUID:
        return self.id

    @property
    def chunk_role(self) -> str:
        return self.metadata.chunk_role

    @property
    def parent_id(self) -> UUID | None:
        return self.metadata.parent_chunk_id
