from pathlib import Path
from uuid import UUID

from app.ingestion.base import BaseParser

from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class TextParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        content = file_path.read_text(
            encoding="utf-8-sig"
        )

        if not content.strip():
            raise ValueError("Document is empty")

        element = DocumentElement(
            element_type="text",
            content=content
        )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=[element],
            metadata={
                "parser": "text",
                "extension": file_path.suffix.lower()
            }
        )