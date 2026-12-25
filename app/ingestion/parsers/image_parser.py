from pathlib import Path
from uuid import UUID
from docling.document_converter import (
    DocumentConverter
)

from app.ingestion.base import BaseParser
from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class ImageParser(BaseParser):

    def __init__(self):

        self.converter = DocumentConverter()

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        result = self.converter.convert(
            str(file_path)
        )

        document = result.document

        elements = []

        for item, level in (
            document.iterate_items()
        ):

            if hasattr(item, "text") and item.text:

                elements.append(
                    DocumentElement(
                        element_type="text",
                        content=item.text,
                        metadata={
                            "label": item.label.value
                        }
                    )
                )

        if not elements:

            elements.append(
                DocumentElement(
                    element_type="image",
                    content=(
                        f"[Image: {file_path.name}]"
                    ),
                    metadata={
                        "format": (
                            file_path.suffix.lower()
                        )
                    }
                )
            )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=elements,
            metadata={
                "parser": "docling_image",
                "page_count": len(document.pages)
            }
        )
