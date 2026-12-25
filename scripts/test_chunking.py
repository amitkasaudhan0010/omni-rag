import json
from pathlib import Path
from app.ingestion.types import ParsedDocument
from app.chunking import ChunkingEngine


def main():
    parsed_file = Path("storage/parsed/parsed_real_estate_faq_test.json")
    if not parsed_file.exists():
        print(f"Parsed file not found: {parsed_file}")
        return

    data = json.loads(parsed_file.read_text(encoding="utf-8"))
    parsed_doc = ParsedDocument(**data)

    print("Testing Recursive Chunking...")
    engine = ChunkingEngine(strategy_type="recursive")
    chunks = engine.chunk(parsed_doc)
    print(f"Generated {len(chunks)} recursive chunks.")

    print("\nTesting Parent-Child Chunking...")
    pc_engine = ChunkingEngine(strategy_type="parent_child")
    pc_chunks = pc_engine.chunk(parsed_doc)
    print(f"Generated {len(pc_chunks)} parent-child chunks.")


if __name__ == "__main__":
    main()
