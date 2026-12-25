from pathlib import Path
from uuid import UUID, uuid4

from app.ingestion.types import (
    DocumentElement,
    ParsedDocument,
)


def make_element(
    content: str,
    element_type: str = "text",
    **kwargs,
) -> DocumentElement:
    return DocumentElement(
        id=str(uuid4()),
        element_type=element_type,
        content=content,
        **kwargs,
    )


def make_document(
    file_path: Path,
    document_id: UUID,
    tenant_id: UUID,
    elements: list[DocumentElement],
    **metadata,
) -> ParsedDocument:
    return ParsedDocument(
        document_id=document_id,
        tenant_id=tenant_id,
        filename=file_path.name,
        elements=elements,
        metadata=metadata,
    )