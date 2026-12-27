import tiktoken

from app.chunking.config import ChunkingConfig
from app.chunking.schemas import DocumentChunk
from app.chunking.recursive import RecursiveChunker
from app.chunking.parent_child import ParentChildChunker
from app.chunking.strategy import StrategySelector
from app.ingestion.types import ParsedDocument


class ChunkingEngine:

    def __init__(
        self,
        config: ChunkingConfig | None = None,
    ):

        self.config = config or ChunkingConfig()

        self.recursive = RecursiveChunker(
            self.config
        )

        self.parent_child = ParentChildChunker(
            self.config
        )

        self.tokenizer = tiktoken.get_encoding(
            self.config.encoding_name
        )

    def count_tokens(self, text: str) -> int:

        return len(
            self.tokenizer.encode(
                text,
                disallowed_special=(),
            )
        )

    def chunk(
        self,
        document: ParsedDocument,
        mode: str = "auto",
    ) -> list[DocumentChunk]:

        chunks: list[DocumentChunk] = []

        for element in document.elements:

            if not element.content.strip():
                continue

            strategy = StrategySelector.select(
                element,
                mode=mode,
            )

            def add_chunk(
                content: str,
                role: str = "standard",
                parent_id=None,
            ) -> DocumentChunk:

                chunk = DocumentChunk(
                    document_id=document.document_id,
                    tenant_id=document.tenant_id,
                    filename=document.filename,
                    content=content,
                    chunk_index=len(chunks),
                    token_count=self.count_tokens(content),
                    element_id=str(element.id),
                    element_type=element.element_type,
                    page_number=element.page_number,
                    section_heading=element.section_heading,
                    strategy=strategy,
                    chunk_role=role,
                    parent_id=parent_id,
                    metadata=dict(element.metadata),
                )

                chunks.append(chunk)

                return chunk

            if strategy == "structured":

                # Preserve small structured elements.
                # Split oversized elements to avoid
                # exceeding the configured chunk size.
                if self.count_tokens(
                    element.content
                ) <= self.config.chunk_size:

                    add_chunk(element.content)

                else:

                    for part in self.recursive.split(
                        element.content
                    ):
                        add_chunk(part)

            elif strategy == "parent_child":

                groups = self.parent_child.split(
                    element.content
                )

                for parent_text, children in groups:

                    parent = add_chunk(
                        parent_text,
                        role="parent",
                    )

                    for child_text in children:

                        add_chunk(
                            child_text,
                            role="child",
                            parent_id=parent.chunk_id,
                        )

            else:

                parts = self.recursive.split(
                    element.content
                )

                for part in parts:
                    add_chunk(part)

        return chunks