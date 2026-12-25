from pathlib import Path
from uuid import UUID
from xml.etree import ElementTree as ET

from app.ingestion.base import BaseParser
from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class XMLParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        raw_text = file_path.read_text(
            encoding="utf-8-sig"
        )

        ET.fromstring(raw_text)

        element = DocumentElement(
            element_type="text",
            content=raw_text,
            metadata={
                "format": "xml"
            }
        )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=[element],
            metadata={
                "parser": "xml"
            }
        )
