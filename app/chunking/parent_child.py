from uuid import uuid4
from app.ingestion.types import ParsedDocument
from app.chunking.strategy import BaseChunkingStrategy
from app.chunking.schemas import Chunk, ChunkMetadata
from app.chunking.config import chunking_config


class ParentChildChunkingStrategy(BaseChunkingStrategy):

    def __init__(
        self,
        parent_size: int = chunking_config.PARENT_CHUNK_SIZE,
        parent_overlap: int = chunking_config.PARENT_CHUNK_OVERLAP,
        child_size: int = chunking_config.CHILD_CHUNK_SIZE,
        child_overlap: int = chunking_config.CHILD_CHUNK_OVERLAP
    ):
        self.parent_size = parent_size
        self.parent_overlap = parent_overlap
        self.child_size = child_size
        self.child_overlap = child_overlap

    def chunk(self, parsed_document: ParsedDocument) -> list[Chunk]:
        chunks = []
        chunk_index = 0

        for element in parsed_document.elements:
            text = element.content
            if not text.strip():
                continue

            parent_start = 0
            text_len = len(text)

            while parent_start < text_len:
                parent_end = min(parent_start + self.parent_size, text_len)
                parent_text = text[parent_start:parent_end]
                parent_id = uuid4()

                parent_metadata = ChunkMetadata(
                    document_id=parsed_document.document_id,
                    tenant_id=parsed_document.tenant_id,
                    filename=parsed_document.filename,
                    page_number=element.page_number,
                    section_heading=element.section_heading,
                    chunk_index=chunk_index,
                    chunk_role="parent",
                    extra={"type": "parent"}
                )

                parent_chunk = Chunk(
                    id=parent_id,
                    content=parent_text,
                    token_count=max(1, len(parent_text) // 4),
                    metadata=parent_metadata,
                    chunk_role_param="parent"
                )
                chunks.append(parent_chunk)
                chunk_index += 1

                child_start = 0
                parent_len = len(parent_text)
                while child_start < parent_len:
                    child_end = min(child_start + self.child_size, parent_len)
                    child_text = parent_text[child_start:child_end]

                    child_metadata = ChunkMetadata(
                        document_id=parsed_document.document_id,
                        tenant_id=parsed_document.tenant_id,
                        filename=parsed_document.filename,
                        page_number=element.page_number,
                        section_heading=element.section_heading,
                        chunk_index=chunk_index,
                        parent_chunk_id=parent_id,
                        chunk_role="child",
                        extra={"type": "child"}
                    )

                    child_chunk = Chunk(
                        content=child_text,
                        token_count=max(1, len(child_text) // 4),
                        metadata=child_metadata,
                        chunk_role_param="child"
                    )
                    chunks.append(child_chunk)
                    chunk_index += 1

                    if child_end == parent_len:
                        break
                    child_start += self.child_size - self.child_overlap

                if parent_end == text_len:
                    break
                parent_start += self.parent_size - self.parent_overlap

        return chunks
