from abc import ABC, abstractmethod
from app.ingestion.types import ParsedDocument
from app.chunking.schemas import Chunk


class BaseChunkingStrategy(ABC):

    @abstractmethod
    def chunk(self, parsed_document: ParsedDocument) -> list[Chunk]:
        raise NotImplementedError
