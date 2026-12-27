from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
)

from app.chunking.config import ChunkingConfig


class ParentChildChunker:

    def __init__(self, config: ChunkingConfig):

        self.parent_splitter = (
            RecursiveCharacterTextSplitter
            .from_tiktoken_encoder(
                encoding_name=config.encoding_name,
                chunk_size=config.parent_size,
                chunk_overlap=0,
            )
        )

        self.child_splitter = (
            RecursiveCharacterTextSplitter
            .from_tiktoken_encoder(
                encoding_name=config.encoding_name,
                chunk_size=config.child_size,
                chunk_overlap=config.child_overlap,
            )
        )

    def split(
        self,
        text: str,
    ) -> list[tuple[str, list[str]]]:

        if not text.strip():
            return []

        parents = self.parent_splitter.split_text(text)

        results = []

        for parent in parents:

            children = self.child_splitter.split_text(
                parent
            )

            results.append((parent, children))

        return results