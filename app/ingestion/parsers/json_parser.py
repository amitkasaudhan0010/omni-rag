import json
from pathlib import Path
from uuid import UUID

from app.ingestion.base import BaseParser
from app.ingestion.parsers.helpers import (
    make_element,
    make_document,
)
from app.ingestion.types import ParsedDocument


class JSONParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID,
    ) -> ParsedDocument:

        data = json.loads(
            file_path.read_text(encoding="utf-8")
        )

        records = data if isinstance(data, list) else [data]

        elements = []

        for index, record in enumerate(records):

            content = json.dumps(
                record,
                ensure_ascii=False,
                indent=2,
            )

            elements.append(
                make_element(
                    content=content,
                    element_type="text",
                    metadata={
                        "record_index": index,
                        "source_format": "json",
                    },
                )
            )

        return make_document(
            file_path,
            document_id,
            tenant_id,
            elements,
            record_count=len(records),
        )