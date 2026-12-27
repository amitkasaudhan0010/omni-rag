from pathlib import Path
from uuid import uuid4

from app.ingestion.router import IngestionRouter
from app.chunking.engine import ChunkingEngine


def main():

    sample_dir = Path("storage/samples")
    output_dir = Path("storage/chunks")

    sample_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    file_path = sample_dir / "employee_policy.txt"

    file_path.write_text(
        """
Employees receive 24 days of paid leave annually.
All leave requests require manager approval.

Employees may work remotely three days per week.
Remote work requires a stable internet connection.

The company provides a monthly travel allowance.
Employees must submit receipts for reimbursement.
""" * 30,
        encoding="utf-8",
    )

    router = IngestionRouter()

    document = router.parse(
        file_path=file_path,
        document_id=uuid4(),
        tenant_id=uuid4(),
    )

    engine = ChunkingEngine()

    chunks = engine.chunk(
        document,
        mode="auto",
    )

    print(f"Total chunks: {len(chunks)}")

    for chunk in chunks:

        print("-" * 50)

        print("Index:", chunk.chunk_index)
        print("Strategy:", chunk.strategy)
        print("Role:", chunk.chunk_role)
        print("Tokens:", chunk.token_count)
        print("Parent ID:", chunk.parent_id)

        print("Content:", chunk.content[:150])

        output_path = (
            output_dir / f"chunk_{chunk.chunk_index}.json"
        )

        output_path.write_text(
            chunk.model_dump_json(indent=2),
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()