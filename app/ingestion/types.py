import uuid
from typing import Optional, Any
from uuid import UUID
from pydantic import BaseModel, Field


class DocumentElement(BaseModel):
    id: UUID = Field(default_factory=uuid.uuid4)
    element_type: str
    content: str
    page_number: Optional[int] = None
    section_heading: Optional[str] = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class ParsedDocument(BaseModel):
    document_id: UUID
    tenant_id: UUID
    filename: str
    elements: list[DocumentElement] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
