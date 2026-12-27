from typing import Any, Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


ElementType = Literal[
    "text",
    "heading",
    "table",
    "image",
    "chart",
    "list"
]


class DocumentElement(BaseModel):

    id: UUID = Field(default_factory=uuid4)

    element_type: ElementType

    content: str

    page_number: int | None = None

    section_heading: str | None = None

    metadata: dict[str, Any] = Field(
        default_factory=dict
    )


class ParsedDocument(BaseModel):

    document_id: UUID

    tenant_id: UUID

    filename: str

    elements: list[DocumentElement] = Field(
        default_factory=list
    )

    metadata: dict[str, Any] = Field(
        default_factory=dict
    )