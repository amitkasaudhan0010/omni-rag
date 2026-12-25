from pathlib import Path
from uuid import UUID
import json

from app.ingestion.base import BaseParser
from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class JSONParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        raw_text = file_path.read_text(
            encoding="utf-8-sig"
        )

        data = json.loads(raw_text)

        pretty_json = json.dumps(
            data,
            indent=2
        )

        element = DocumentElement(
            element_type="text",
            content=pretty_json,
            metadata={
                "format": "json"
            }
        )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=[element],
            metadata={
                "parser": "json"
            }
        )
