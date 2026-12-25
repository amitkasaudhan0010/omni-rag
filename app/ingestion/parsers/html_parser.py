from pathlib import Path
from uuid import UUID
from bs4 import BeautifulSoup

from app.ingestion.base import BaseParser
from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class HTMLParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        html_content = file_path.read_text(
            encoding="utf-8-sig"
        )

        soup = BeautifulSoup(
            html_content,
            "html.parser"
        )

        for script_or_style in soup(
            ["script", "style"]
        ):
            script_or_style.decompose()

        elements = []

        for tag in soup.find_all(
            [
                "h1",
                "h2",
                "h3",
                "h4",
                "h5",
                "h6",
                "p",
                "li"
            ]
        ):

            text = tag.get_text(strip=True)

            if not text:
                continue

            element_type = (
                "heading"
                if tag.name.startswith("h")
                else "list"
                if tag.name == "li"
                else "text"
            )

            elements.append(
                DocumentElement(
                    element_type=element_type,
                    content=text,
                    metadata={
                        "tag": tag.name
                    }
                )
            )

        if not elements:

            elements.append(
                DocumentElement(
                    element_type="text",
                    content=soup.get_text(
                        separator="\n",
                        strip=True
                    )
                )
            )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=elements,
            metadata={
                "parser": "html"
            }
        )
