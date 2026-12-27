from pathlib import Path
from uuid import UUID

import torch
_original_torch_load = torch.load

def _patched_torch_load(*args, **kwargs):
    kwargs["weights_only"] = False
    return _original_torch_load(*args, **kwargs)

torch.load = _patched_torch_load

from docling.document_converter import (
    DocumentConverter,
    PdfFormatOption
)

from docling.datamodel.base_models import InputFormat

from docling.datamodel.pipeline_options import (
    PdfPipelineOptions
)

from app.ingestion.base import BaseParser

from app.ingestion.types import (
    ParsedDocument,
    DocumentElement
)


class PDFParser(BaseParser):

    def __init__(self):

        options = PdfPipelineOptions()

        options.do_ocr = True

        options.do_table_structure = True

        options.generate_page_images = True

        options.generate_picture_images = True

        self.converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(
                    pipeline_options=options
                )
            }
        )

    def parse(
        self,
        file_path: Path,
        document_id: UUID,
        tenant_id: UUID
    ) -> ParsedDocument:

        result = self.converter.convert(
            str(file_path)
        )

        document = result.document

        elements = []

        for item, level in document.iterate_items():

            label = item.label.value

            page_number = None

            if item.prov:
                page_number = item.prov[0].page_no

            if label == "table":

                content = item.export_to_markdown(
                    doc=document
                )

                element_type = "table"

            elif label == "picture":

                content = ""

                element_type = "image"

            elif hasattr(item, "text"):

                content = item.text

                if label in {
                    "title",
                    "section_header"
                }:
                    element_type = "heading"

                elif label == "list_item":
                    element_type = "list"

                else:
                    element_type = "text"

            else:
                continue

            elements.append(
                DocumentElement(
                    element_type=element_type,
                    content=content,
                    page_number=page_number,
                    metadata={
                        "label": label,
                        "level": level,
                        "source_ref": item.self_ref
                    }
                )
            )

        return ParsedDocument(
            document_id=document_id,
            tenant_id=tenant_id,
            filename=file_path.name,
            elements=elements,
            metadata={
                "parser": "docling",
                "page_count": len(document.pages)
            }
        )