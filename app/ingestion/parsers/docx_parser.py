from pathlib import Path
from uuid import UUID
from docx import Document as DocxDocument

from app.ingestion.base import BaseParser
from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class DocxParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        doc = DocxDocument(file_path)

        elements = []

        current_heading = None

        for p in doc.paragraphs:

            text = p.text.strip()

            if not text:
                continue

            if p.style.name.startswith("Heading"):
                element_type = "heading"
                current_heading = text

            elif p.style.name.startswith("List"):
                element_type = "list"

            else:
                element_type = "text"

            elements.append(
                DocumentElement(
                    element_type=element_type,
                    content=text,
                    section_heading=current_heading,
                    metadata={
                        "style": p.style.name
                    }
                )
            )

        for table in doc.tables:

            table_data = []

            for row in table.rows:

                table_data.append(
                    [
                        cell.text.strip()
                        for cell in row.cells
                    ]
                )

            if table_data:

                header = " | ".join(
                    table_data[0]
                )

                separator = " | ".join(
                    ["---"] * len(table_data[0])
                )

                rows_md = "\n".join(
                    [
                        f"| {' | '.join(row)} |"
                        for row in table_data[1:]
                    ]
                )

                markdown_table = (
                    f"| {header} |\n"
                    f"| {separator} |\n"
                    f"{rows_md}"
                )

                elements.append(
                    DocumentElement(
                        element_type="table",
                        content=markdown_table,
                        section_heading=current_heading
                    )
                )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=elements,
            metadata={
                "parser": "docx",
                "paragraph_count": len(
                    doc.paragraphs
                ),
                "table_count": len(doc.tables)
            }
        )
