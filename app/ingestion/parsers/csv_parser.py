from pathlib import Path
from uuid import UUID
import pandas as pd

from app.ingestion.base import BaseParser
from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class CSVParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        df = pd.read_csv(file_path)

        markdown_table = df.to_markdown(
            index=False
        )

        element = DocumentElement(
            element_type="table",
            content=markdown_table,
            metadata={
                "rows": len(df),
                "columns": list(df.columns)
            }
        )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=[element],
            metadata={
                "parser": "csv",
                "row_count": len(df)
            }
        )
