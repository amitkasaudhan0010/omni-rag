from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
)

from app.chunking.config import ChunkingConfig


class RecursiveChunker:

    def __init__(self, config: ChunkingConfig):

        self.config = config

        self.splitter = (
            RecursiveCharacterTextSplitter
            .from_tiktoken_encoder(
                encoding_name=config.encoding_name,
                chunk_size=config.chunk_size,
                chunk_overlap=config.chunk_overlap,
                separators=[
                    "\n\n",
                    "\n",
                    ". ",
                    " ",
                    "",
                ],
            )
        )

    def split(self, text: str) -> list[str]:

        if not text.strip():
            return []

        return self.splitter.split_text(text)