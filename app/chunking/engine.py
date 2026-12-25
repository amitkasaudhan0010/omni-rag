from app.ingestion.types import ParsedDocument
from app.chunking.schemas import Chunk, ChunkingStrategyType
from app.chunking.recursive import RecursiveChunkingStrategy
from app.chunking.parent_child import ParentChildChunkingStrategy


class ChunkingEngine:

    def __init__(self, strategy_type: ChunkingStrategyType = "recursive"):
        self.strategy_type = strategy_type
        if strategy_type == "recursive":
            self.strategy = RecursiveChunkingStrategy()
        elif strategy_type == "parent_child":
            self.strategy = ParentChildChunkingStrategy()
        else:
            raise ValueError(f"Unknown chunking strategy: {strategy_type}")

    def chunk(self, parsed_document: ParsedDocument) -> list[Chunk]:
        return self.strategy.chunk(parsed_document)
