from pathlib import Path
from app.ingestion.types import ParsedDocument
from app.chunking.strategy import BaseChunkingStrategy
from app.chunking.schemas import Chunk, ChunkMetadata
from app.chunking.config import chunking_config


class RecursiveChunkingStrategy(BaseChunkingStrategy):

    def __init__(self, chunk_size: int = chunking_config.chunk_size, overlap: int = chunking_config.chunk_overlap):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, parsed_document: ParsedDocument) -> list[Chunk]:
        chunks = []
        chunk_index = 0

        for element in parsed_document.elements:
            text = element.content
            if not text.strip():
                continue

            start = 0
            text_len = len(text)

            while start < text_len:
                end = min(start + self.chunk_size, text_len)
                chunk_text = text[start:end]

                metadata = ChunkMetadata(
                    document_id=parsed_document.document_id,
                    tenant_id=parsed_document.tenant_id,
                    filename=parsed_document.filename,
                    page_number=element.page_number,
                    section_heading=element.section_heading,
                    chunk_index=chunk_index,
                    chunk_role="chunk"
                )

                token_count = len(chunk_text) // 4

                chunks.append(
                    Chunk(
                        content=chunk_text,
                        token_count=max(1, token_count),
                        metadata=metadata
                    )
                )

                chunk_index += 1
                if end == text_len:
                    break
                start += self.chunk_size - self.overlap

        return chunks
