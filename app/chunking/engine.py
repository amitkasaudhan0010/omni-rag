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

    def chunk(self, parsed_document: ParsedDocument, mode: str = "recursive", **kwargs) -> list[Chunk]:
        if mode == "parent_child":
            strategy = ParentChildChunkingStrategy(**kwargs)
        elif mode == "recursive":
            strategy = RecursiveChunkingStrategy(**kwargs)
        else:
            strategy = self.strategy

        return strategy.chunk(parsed_document)
