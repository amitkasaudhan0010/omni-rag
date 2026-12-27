from pathlib import Path
from uuid import UUID

from pptx import Presentation

from app.ingestion.base import BaseParser
from app.ingestion.parsers.helpers import (
    make_element,
    make_document,
)
from app.ingestion.types import ParsedDocument


class PPTXParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID,
    ) -> ParsedDocument:

        presentation = Presentation(file_path)
        elements = []

        for slide_number, slide in enumerate(
            presentation.slides, start=1
        ):

            title = (
                slide.shapes.title.text
                if slide.shapes.title
                else None
            )

            for shape in slide.shapes:

                if shape.has_text_frame:

                    content = shape.text.strip()

                    if content:
                        elements.append(
                            make_element(
                                content=content,
                                element_type="text",
                                page_number=slide_number,
                                section_heading=title,
                                metadata={
                                    "slide_number": slide_number
                                },
                            )
                        )

                elif shape.has_table:

                    rows = [
                        " | ".join(
                            cell.text for cell in row.cells
                        )
                        for row in shape.table.rows
                    ]

                    elements.append(
                        make_element(
                            content="\n".join(rows),
                            element_type="table",
                            page_number=slide_number,
                            section_heading=title,
                            metadata={
                                "slide_number": slide_number
                            },
                        )
                    )

        return make_document(
            file_path,
            document_id,
            tenant_id,
            elements,
            slide_count=len(presentation.slides),
        )