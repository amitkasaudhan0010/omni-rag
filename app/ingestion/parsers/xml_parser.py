from pathlib import Path
from uuid import UUID

from defusedxml import ElementTree

from app.ingestion.base import BaseParser
from app.ingestion.parsers.helpers import (
    make_element,
    make_document,
)
from app.ingestion.types import ParsedDocument


class XMLParser(BaseParser):

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID,
    ) -> ParsedDocument:

        tree = ElementTree.parse(file_path)
        root = tree.getroot()

        elements = []

        for node in root.iter():

            if len(node) > 0:
                continue

            value = (node.text or "").strip()

            if not value:
                continue

            elements.append(
                make_element(
                    content=f"{node.tag}: {value}",
                    metadata={
                        "tag": node.tag,
                        "attributes": dict(node.attrib),
                        "root_tag": root.tag,
                    },
                )
            )

        return make_document(
            file_path,
            document_id,
            tenant_id,
            elements,
            source_format="xml",
        )