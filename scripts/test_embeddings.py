from pathlib import Path
from uuid import uuid4

from app.ingestion.router import IngestionRouter
from app.chunking.engine import ChunkingEngine

from app.embeddings.config import EmbeddingConfig
from app.embeddings.factory import (
    create_embedding_provider,
)
from app.embeddings.service import EmbeddingService


def main():

    sample_dir = Path("storage/samples")
    output_dir = Path("storage/embeddings")

    sample_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = sample_dir / "embedding_test.txt"

    file_path.write_text(
        """
Employees receive 24 days of paid annual leave.

Leave requests must be approved by a manager.

Employees may work remotely three days per week.

The company provides health insurance to employees.

Travel expenses are reimbursed after submission
of valid receipts.
""",
        encoding="utf-8",
    )

    tenant_id = uuid4()
    document_id = uuid4()

    # Step 1: Parse document
    router = IngestionRouter()

    document = router.parse(
        file_path=file_path,
        document_id=document_id,
        tenant_id=tenant_id,
    )

    # Step 2: Generate chunks
    chunker = ChunkingEngine()

    chunks = chunker.chunk(
        document,
        mode="auto",
    )

    print("Total chunks:", len(chunks))

    # Step 3: Initialize embedding provider
    config = EmbeddingConfig()

    provider = create_embedding_provider(config)

    service = EmbeddingService(
        provider=provider,
        config=config,
    )

    # Step 4: Generate embeddings
    records = service.embed_chunks(chunks)

    print("Total embeddings:", len(records))

    # Step 5: Save output for inspection
    for i, record in enumerate(records):

        output_path = output_dir / f"embedding_{i}.json"

        output_path.write_text(
            record.model_dump_json(indent=2),
            encoding="utf-8",
        )

        print("-" * 40)
        print("Chunk ID:", record.chunk_id)
        print("Model:", record.model_name)
        print("Dimensions:", record.dimensions)
        print("Vector preview:", record.vector[:5])

    # Step 6: Embed a user query
    query = "How many vacation days do employees get?"

    query_vector = service.embed_query(query)

    print("Query:", query)
    print("Query dimensions:", len(query_vector))


if __name__ == "__main__":
    main()