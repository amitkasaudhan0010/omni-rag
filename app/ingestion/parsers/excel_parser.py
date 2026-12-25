from pathlib import Path
from uuid import UUID
import pandas as pd

from app.ingestion.base import BaseParser
from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class ExcelParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        excel_file = pd.ExcelFile(file_path)

        elements = []

        for sheet_name in excel_file.sheet_names:

            df = excel_file.parse(sheet_name)

            markdown_table = df.to_markdown(
                index=False
            )

            elements.append(
                DocumentElement(
                    element_type="table",
                    content=markdown_table,
                    section_heading=f"Sheet: {sheet_name}",
                    metadata={
                        "sheet_name": sheet_name,
                        "rows": len(df)
                    }
                )
            )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=elements,
            metadata={
                "parser": "excel",
                "sheets": excel_file.sheet_names
            }
        )
