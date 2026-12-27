from pathlib import Path
from uuid import UUID

from docling.document_converter import DocumentConverter

from app.ingestion.base import BaseParser
from app.ingestion.parsers.helpers import (
    make_element,
    make_document,
)
from app.ingestion.types import ParsedDocument


class ImageParser(BaseParser):

    def __init__(self):
        self.converter = DocumentConverter()

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID,
    ) -> ParsedDocument:

        result = self.converter.convert(file_path)

        content = result.document.export_to_markdown()

        elements = []

        if content.strip():
            elements.append(
                make_element(
                    content=content,
                    element_type="image",
                    page_number=1,
                    metadata={
                        "source_format": file_path.suffix,
                        "extraction": "docling",
                    },
                )
            )

        return make_document(
            file_path,
            document_id,
            tenant_id,
            elements,
            source_format="image",
        )