from pathlib import Path
from uuid import UUID

import pandas as pd

from app.ingestion.base import BaseParser
from app.ingestion.parsers.helpers import (
    make_element,
    make_document,
)
from app.ingestion.types import ParsedDocument


class CSVParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID,
    ) -> ParsedDocument:

        df = pd.read_csv(
            file_path,
            dtype=str,
            keep_default_na=False,
        )

        elements = []

        for index, row in df.iterrows():
            content = " | ".join(
                f"{column}: {value}"
                for column, value in row.items()
            )

            elements.append(
                make_element(
                    content=content,
                    element_type="table",
                    metadata={
                        "row_number": int(index) + 2,
                        "columns": list(df.columns),
                        "source_format": "csv",
                    },
                )
            )

        return make_document(
            file_path,
            document_id,
            tenant_id,
            elements,
            row_count=len(df),
            column_count=len(df.columns),
        )