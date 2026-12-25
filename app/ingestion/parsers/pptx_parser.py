from pathlib import Path
from uuid import UUID
from pptx import Presentation

from app.ingestion.base import BaseParser
from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class PptxParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        prs = Presentation(file_path)

        elements = []

        for slide_idx, slide in enumerate(
            prs.slides,
            start=1
        ):

            slide_title = f"Slide {slide_idx}"

            for shape in slide.shapes:

                if shape.has_text_frame:

                    for paragraph in (
                        shape.text_frame.paragraphs
                    ):

                        text = paragraph.text.strip()

                        if not text:
                            continue

                        if (
                            shape
                            == slide.shapes.title
                        ):
                            element_type = (
                                "heading"
                            )
                            slide_title = text

                        else:
                            element_type = "text"

                        elements.append(
                            DocumentElement(
                                element_type=element_type,
                                content=text,
                                page_number=slide_idx,
                                section_heading=slide_title,
                                metadata={
                                    "slide_number": slide_idx
                                }
                            )
                        )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=elements,
            metadata={
                "parser": "pptx",
                "slide_count": len(prs.slides)
            }
        )
