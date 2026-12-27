from pathlib import Path
from uuid import UUID

from bs4 import BeautifulSoup

from app.ingestion.base import BaseParser
from app.ingestion.parsers.helpers import (
    make_element,
    make_document,
)
from app.ingestion.types import ParsedDocument


class HTMLParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID,
    ) -> ParsedDocument:

        html = file_path.read_text(encoding="utf-8")
        soup = BeautifulSoup(html, "html.parser")

        for tag in soup(
            ["script", "style", "nav", "footer"]
        ):
            tag.decompose()

        elements = []
        current_heading = None

        for tag in soup.find_all(
            ["h1", "h2", "h3", "h4", "p", "li", "table"]
        ):

            if tag.find_parent("table"):
                continue

            content = tag.get_text(" ", strip=True)

            if not content:
                continue

            if tag.name.startswith("h"):
                element_type = "heading"
                current_heading = content
            elif tag.name == "table":
                element_type = "table"
            elif tag.name == "li":
                element_type = "list"
            else:
                element_type = "text"

            elements.append(
                make_element(
                    content=content,
                    element_type=element_type,
                    section_heading=current_heading,
                )
            )

        return make_document(
            file_path,
            document_id,
            tenant_id,
            elements,
            source_format="html",
        )