from pathlib import Path
from uuid import UUID

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

from app.ingestion.base import BaseParser
from app.ingestion.parsers.helpers import (
    make_element,
    make_document,
)
from app.ingestion.types import ParsedDocument


class DOCXParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID,
    ) -> ParsedDocument:

        doc = Document(file_path)
        elements = []
        current_heading = None

        for block in doc.iter_inner_content():

            if isinstance(block, Paragraph):

                content = block.text.strip()

                if not content:
                    continue

                is_heading = (
                    block.style.name.startswith("Heading")
                )

                if is_heading:
                    current_heading = content

                elements.append(
                    make_element(
                        content=content,
                        element_type=(
                            "heading" if is_heading else "text"
                        ),
                        section_heading=current_heading,
                    )
                )

            elif isinstance(block, Table):

                rows = []

                for row in block.rows:
                    rows.append(
                        " | ".join(
                            cell.text.strip()
                            for cell in row.cells
                        )
                    )

                elements.append(
                    make_element(
                        content="\n".join(rows),
                        element_type="table",
                        section_heading=current_heading,
                    )
                )

        return make_document(
            file_path,
            document_id,
            tenant_id,
            elements,
            source_format="docx",
        )