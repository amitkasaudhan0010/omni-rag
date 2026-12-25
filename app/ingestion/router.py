from pathlib import Path
from uuid import UUID

from app.ingestion.parsers.text_parser import TextParser
from app.ingestion.parsers.pdf_parser import PDFParser
from app.ingestion.parsers.csv_parser import CSVParser
from app.ingestion.parsers.excel_parser import ExcelParser
from app.ingestion.parsers.html_parser import HTMLParser
from app.ingestion.parsers.json_parser import JSONParser
from app.ingestion.parsers.xml_parser import XMLParser
from app.ingestion.parsers.docx_parser import DocxParser
from app.ingestion.parsers.pptx_parser import PptxParser
from app.ingestion.parsers.image_parser import ImageParser

from app.ingestion.types import ParsedDocument


class IngestionRouter:

    def __init__(self):

        self.text_parser = TextParser()
        self.pdf_parser = None
        self.csv_parser = None
        self.excel_parser = None
        self.html_parser = None
        self.json_parser = None
        self.xml_parser = None
        self.docx_parser = None
        self.pptx_parser = None
        self.image_parser = None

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

        elif extension == ".csv":
            if self.csv_parser is None:
                self.csv_parser = CSVParser()
            parser = self.csv_parser

        elif extension in {".xlsx", ".xls"}:
            if self.excel_parser is None:
                self.excel_parser = ExcelParser()
            parser = self.excel_parser

        elif extension in {".html", ".htm"}:
            if self.html_parser is None:
                self.html_parser = HTMLParser()
            parser = self.html_parser

        elif extension == ".json":
            if self.json_parser is None:
                self.json_parser = JSONParser()
            parser = self.json_parser

        elif extension == ".xml":
            if self.xml_parser is None:
                self.xml_parser = XMLParser()
            parser = self.xml_parser

        elif extension == ".docx":
            if self.docx_parser is None:
                self.docx_parser = DocxParser()
            parser = self.docx_parser

        elif extension == ".pptx":
            if self.pptx_parser is None:
                self.pptx_parser = PptxParser()
            parser = self.pptx_parser

        elif extension in {".png", ".jpg", ".jpeg", ".tiff"}:
            if self.image_parser is None:
                self.image_parser = ImageParser()
            parser = self.image_parser

        else:
            raise ValueError(
                f"Unsupported file type: {extension}"
            )

        return parser.parse(
            file_path=file_path,
            document_id=document_id,
            tenant_id=tenant_id
        )
