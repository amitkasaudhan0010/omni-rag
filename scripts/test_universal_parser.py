import json
from pathlib import Path
from uuid import uuid4

from app.ingestion.router import IngestionRouter


def main():

    router = IngestionRouter()

    test_dir = Path("test_files")

    output_dir = Path("storage/parsed")

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    if not test_dir.exists():
        print("test_dir does not exist:", test_dir)
        return

    test_files = list(test_dir.glob("*"))

    print(f"Found {len(test_files)} test files.")

    for file_path in test_files:

        if file_path.is_file():

            try:

                print(f"\nParsing: {file_path.name}")

                parsed_doc = router.parse(
                    file_path=file_path,
                    document_id=uuid4(),
                    tenant_id=uuid4()
                )

                out_file = (
                    output_dir
                    / f"parsed_{file_path.stem}.json"
                )

                out_file.write_text(
                    parsed_doc.model_dump_json(
                        indent=2
                    ),
                    encoding="utf-8"
                )

                print(
                    "Success! Elements:",
                    len(parsed_doc.elements),
                    "Output:",
                    out_file
                )

            except Exception as e:

                print(
                    f"Failed to parse {file_path.name}: {e}"
                )


if __name__ == "__main__":
    main()
