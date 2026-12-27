from pathlib import Path
from uuid import UUID

from app.ingestion.base import BaseParser
from app.ingestion.types import ParsedDocument

from app.ingestion.parsers.text_parser import TextParser
from app.ingestion.parsers.csv_parser import CSVParser
from app.ingestion.parsers.excel_parser import ExcelParser
from app.ingestion.parsers.json_parser import JSONParser
from app.ingestion.parsers.html_parser import HTMLParser
from app.ingestion.parsers.xml_parser import XMLParser
from app.ingestion.parsers.docx_parser import DOCXParser
from app.ingestion.parsers.pptx_parser import PPTXParser


class IngestionRouter:

    def __init__(self):

        self.parsers: dict[str, BaseParser] = {
            ".txt": TextParser(),
            ".md": TextParser(),
            ".csv": CSVParser(),
            ".xlsx": ExcelParser(),
            ".json": JSONParser(),
            ".html": HTMLParser(),
            ".htm": HTMLParser(),
            ".xml": XMLParser(),
            ".docx": DOCXParser(),
            ".pptx": PPTXParser(),
        }

    def get_parser(self, extension: str) -> BaseParser:

        extension = extension.lower()

        if extension == ".pdf":
            from app.ingestion.parsers.pdf_parser import (
                PDFParser,
            )
            return PDFParser()

        if extension in {".png", ".jpg", ".jpeg"}:
            from app.ingestion.parsers.image_parser import (
                ImageParser,
            )
            return ImageParser()

        parser = self.parsers.get(extension)

        if parser is None:
            raise ValueError(
                f"Unsupported file format: {extension}"
            )

        return parser

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID,
    ) -> ParsedDocument:

        if not file_path.is_file():
            raise FileNotFoundError(str(file_path))

        parser = self.get_parser(file_path.suffix)

        return parser.parse(
            file_path=file_path,
            document_id=document_id,
            tenant_id=tenant_id,
        )