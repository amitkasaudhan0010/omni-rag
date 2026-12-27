import json
from pathlib import Path
from uuid import uuid4

from app.ingestion.router import IngestionRouter


def main():

    sample_dir = Path("storage/samples")
    output_dir = Path("storage/parsed")

    sample_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    samples = {
        "products.csv": (
            "Product,Price,Stock\n"
            "Laptop,65000,12\n"
            "Mouse,1200,45\n"
        ),
        "company.json": json.dumps({
            "company": "Example Ltd",
            "department": "Engineering",
            "employees": 120,
        }),
        "policy.html": (
            "<h1>Return Policy</h1>"
            "<p>Products can be returned within 30 days.</p>"
        ),
        "products.xml": (
            "<products>"
            "<product><name>Laptop</name>"
            "<price>65000</price></product>"
            "</products>"
        ),
    }

    for filename, content in samples.items():
        (sample_dir / filename).write_text(
            content,
            encoding="utf-8",
        )

    router = IngestionRouter()
    tenant_id = uuid4()

    for filename in samples:

        file_path = sample_dir / filename

        result = router.parse(
            file_path=file_path,
            document_id=uuid4(),
            tenant_id=tenant_id,
        )

        output_path = (
            output_dir / f"{file_path.stem}"
            f"_{file_path.suffix[1:]}.json"
        )

        output_path.write_text(
            result.model_dump_json(indent=2),
            encoding="utf-8",
        )

        print(
            f"SUCCESS: {filename} | "
            f"Elements: {len(result.elements)}"
        )

        print(f"Saved: {output_path}")


if __name__ == "__main__":
    main()