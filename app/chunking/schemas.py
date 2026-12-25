from typing import Any, Literal
from uuid import UUID, uuid4
from pydantic import BaseModel, Field, ConfigDict, model_validator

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
    token_count: int = 0
    metadata: ChunkMetadata | None = None

    document_id_param: UUID | None = Field(default=None, alias="document_id")
    tenant_id_param: UUID | None = Field(default=None, alias="tenant_id")
    filename_param: str | None = Field(default=None, alias="filename")
    page_number_param: int | None = Field(default=None, alias="page_number")
    section_heading_param: str | None = Field(default=None, alias="section_heading")
    chunk_index_param: int | None = Field(default=None, alias="chunk_index")
    chunk_role_param: str | None = Field(default=None, alias="chunk_role")
    strategy_param: str | None = Field(default=None, alias="strategy")

    model_config = ConfigDict(populate_by_name=True)

    @model_validator(mode="after")
    def ensure_metadata(self) -> "Chunk":
        if self.metadata is None:
            self.metadata = ChunkMetadata(
                document_id=self.document_id_param or uuid4(),
                tenant_id=self.tenant_id_param or uuid4(),
                filename=self.filename_param or "document.txt",
                page_number=self.page_number_param,
                section_heading=self.section_heading_param,
                chunk_index=self.chunk_index_param if self.chunk_index_param is not None else 0,
                chunk_role=self.chunk_role_param or "chunk"
            )
        return self

    @property
    def document_id(self) -> UUID:
        if "document_id" in self.__dict__:
            return self.__dict__["document_id"]
        if self.document_id_param:
            return self.document_id_param
        return self.metadata.document_id

    @property
    def tenant_id(self) -> UUID:
        if "tenant_id" in self.__dict__:
            return self.__dict__["tenant_id"]
        if self.tenant_id_param:
            return self.tenant_id_param
        return self.metadata.tenant_id

    @property
    def page_number(self) -> int | None:
        if "page_number" in self.__dict__:
            return self.__dict__["page_number"]
        if self.page_number_param is not None:
            return self.page_number_param
        return self.metadata.page_number

    @property
    def section_heading(self) -> str | None:
        if "section_heading" in self.__dict__:
            return self.__dict__["section_heading"]
        if self.section_heading_param:
            return self.section_heading_param
        return self.metadata.section_heading

    @property
    def chunk_id(self) -> UUID:
        return self.id

    @property
    def chunk_role(self) -> str:
        if "chunk_role" in self.__dict__:
            return self.__dict__["chunk_role"]
        if self.chunk_role_param:
            return self.chunk_role_param
        if self.metadata:
            return self.metadata.chunk_role
        return "chunk"

    @property
    def parent_id(self) -> UUID | None:
        return self.metadata.parent_chunk_id


DocumentChunk = Chunk
