from pathlib import Path
from uuid import UUID

from app.ingestion.parsers.text_parser import TextParser
from app.ingestion.parsers.pdf_parser import PDFParser

from app.ingestion.types import ParsedDocument


class IngestionRouter:

    def __init__(self):

        self.text_parser = TextParser()

        self.pdf_parser = None

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        extension = file_path.suffix.lower()

        if extension in {".txt", ".md"}:

            parser = self.text_parser

        elif extension == ".pdf":

            if self.pdf_parser is None:
                self.pdf_parser = PDFParser()

            parser = self.pdf_parser

        else:

            raise ValueError(
                f"Unsupported file type: {extension}"
            )

        return parser.parse(
            file_path=file_path,
            document_id=document_id,
            tenant_id=tenant_id
        )