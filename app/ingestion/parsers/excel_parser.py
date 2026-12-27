from pathlib import Path
from uuid import UUID

import pandas as pd

from app.ingestion.base import BaseParser
from app.ingestion.parsers.helpers import (
    make_element,
    make_document,
)
from app.ingestion.types import ParsedDocument


class ExcelParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID,
    ) -> ParsedDocument:

        sheets = pd.read_excel(
            file_path,
            sheet_name=None,
            dtype=str,
            keep_default_na=False,
            engine="openpyxl",
        )

        elements = []

        for sheet_name, df in sheets.items():

            elements.append(
                make_element(
                    content=sheet_name,
                    element_type="heading",
                    metadata={"sheet": sheet_name},
                )
            )

            for index, row in df.iterrows():

                content = " | ".join(
                    f"{column}: {value}"
                    for column, value in row.items()
                )

                elements.append(
                    make_element(
                        content=content,
                        element_type="table",
                        section_heading=sheet_name,
                        metadata={
                            "sheet": sheet_name,
                            "row_number": int(index) + 2,
                            "columns": list(df.columns),
                        },
                    )
                )

        return make_document(
            file_path,
            document_id,
            tenant_id,
            elements,
            sheet_count=len(sheets),
        )