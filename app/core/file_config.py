from pathlib import Path


MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB

UPLOAD_DIRECTORY = Path("storage/uploads")


ALLOWED_EXTENSIONS = {

    ".pdf",
    ".docx",
    ".doc",
    ".pptx",
    ".ppt",
    ".xlsx",
    ".xls",
    ".csv",
    ".html",
    ".htm",
    ".png",
    ".jpg",
    ".jpeg",
    ".tiff",
    ".txt",
    ".md",
    ".json",
    ".xml"

}