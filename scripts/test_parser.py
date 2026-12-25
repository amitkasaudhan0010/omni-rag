import json

from pathlib import Path
from uuid import uuid4

from app.ingestion.router import IngestionRouter


def main():

    file_path = Path(
        "test_files/real_estate_faq_test.pdf"
    )

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    router = IngestionRouter()

    parsed_document = router.parse(
        file_path=file_path,
        document_id=uuid4(),
        tenant_id=uuid4()
    )

    output_directory = Path(
        "storage/parsed"
    )

    output_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = (
        output_directory / "parsed_document.json"
    )

    output_file.write_text(
        parsed_document.model_dump_json(indent=2),
        encoding="utf-8"
    )

    print("Parsing completed")

    print("Elements:", len(parsed_document.elements))

    print("Metadata:", parsed_document.metadata)

    print("Output:", output_file)


if __name__ == "__main__":
    main()