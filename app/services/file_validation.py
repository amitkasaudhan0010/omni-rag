import io
import json
import zipfile

from pathlib import Path

import magic

from app.core.file_config import (
    ALLOWED_EXTENSIONS,
    MAX_FILE_SIZE
)


class FileValidationError(Exception):
    pass


def validate_file(filename: str, content: bytes):

    extension = Path(filename).suffix.lower()

    # 1. Validate extension

    if extension not in ALLOWED_EXTENSIONS:

        raise FileValidationError(
            "Unsupported file extension"
        )

    # 2. Validate size

    if not content:

        raise FileValidationError(
            "Empty files are not allowed"
        )

    if len(content) > MAX_FILE_SIZE:

        raise FileValidationError(
            "File exceeds the 50 MB limit"
        )

    # 3. Inspect file signature

    detected_mime = magic.from_buffer(
        content[:8192],
        mime=True
    )

    signatures = {

        ".pdf": lambda: content.startswith(b"%PDF-"),

        ".png": lambda: content.startswith(
            b"\x89PNG\r\n\x1a\n"
        ),

        ".jpg": lambda: content.startswith(
            b"\xff\xd8\xff"
        ),

        ".jpeg": lambda: content.startswith(
            b"\xff\xd8\xff"
        ),

        ".tiff": lambda: (
            content.startswith(b"II*\x00")
            or content.startswith(b"MM\x00*")
            or content.startswith(b"II+\x00")
            or content.startswith(b"MM\x00+")
        ),

        ".doc": lambda: content.startswith(
            b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
        ),

        ".xls": lambda: content.startswith(
            b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
        ),

        ".ppt": lambda: content.startswith(
            b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
        )

    }

    if extension in signatures:

        if not signatures[extension]():

            raise FileValidationError(
                "File content does not match its extension"
            )

    # 4. Validate modern Office formats

    office_formats = {

        ".docx": "word/document.xml",

        ".xlsx": "xl/workbook.xml",

        ".pptx": "ppt/presentation.xml"

    }

    if extension in office_formats:

        try:

            with zipfile.ZipFile(
                io.BytesIO(content)
            ) as archive:

                if office_formats[extension] not in archive.namelist():

                    raise FileValidationError(
                        "Invalid Office document"
                    )

        except zipfile.BadZipFile:

            raise FileValidationError(
                "Invalid Office archive"
            )

    # 5. Validate textual formats

    text_extensions = {

        ".csv",
        ".html",
        ".htm",
        ".txt",
        ".md",
        ".json",
        ".xml"

    }

    if extension in text_extensions:

        try:

            text = content.decode("utf-8-sig")

        except UnicodeDecodeError:

            raise FileValidationError(
                "Invalid UTF-8 text document"
            )

        if extension == ".json":

            try:

                json.loads(text)

            except json.JSONDecodeError:

                raise FileValidationError(
                    "Invalid JSON document"
                )

        if extension in {".html", ".htm"}:

            if "<html" not in text.lower() and "<!doctype html" not in text.lower():

                raise FileValidationError(
                    "Invalid HTML document"
                )

    return detected_mime