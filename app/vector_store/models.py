from typing import Any
from pydantic import BaseModel, Field
from app.models.document_chunk import DocumentChunk as VectorChunk


class CollectionInfo(BaseModel):
    name: str
    vector_size: int
    distance: str = "Cosine"
    points_count: int = 0


__all__ = ["VectorChunk", "CollectionInfo"]
