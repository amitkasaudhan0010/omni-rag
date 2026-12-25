from uuid import UUID
from app.vector_store.repository import QdrantRepository
from app.vector_store.schemas import SearchQuery, SearchResult, VectorPayload


class VectorStoreService:

    def __init__(self, repository: QdrantRepository | None = None):
        self.repository = repository or QdrantRepository()

    def ensure_collection(self, collection_name: str, vector_size: int = 384) -> bool:
        return self.repository.create_collection_if_not_exists(collection_name, vector_size)

    def upsert_chunks(self, collection_name: str, records: list) -> bool:
        points = []
        for rec in records:
            pt_id = getattr(rec, "chunk_id", getattr(rec, "id", None))
            vector = getattr(rec, "vector", getattr(rec, "embeddings", None))
            doc_id = getattr(rec, "document_id", getattr(getattr(rec, "metadata", None), "document_id", ""))
            ten_id = getattr(rec, "tenant_id", getattr(getattr(rec, "metadata", None), "tenant_id", ""))
            content = getattr(rec, "content", "")
            page_no = getattr(rec, "page_number", getattr(getattr(rec, "metadata", None), "page_number", None))
            sec_heading = getattr(rec, "section_heading", getattr(getattr(rec, "metadata", None), "section_heading", None))
            meta = getattr(rec, "metadata", {})
            extra_payload = meta if isinstance(meta, dict) else (meta.model_dump() if hasattr(meta, "model_dump") else {})

            payload = {
                "document_id": str(doc_id),
                "tenant_id": str(ten_id),
                "chunk_id": str(pt_id),
                "content": content,
                "page_number": page_no,
                "section_heading": sec_heading,
                "extra": extra_payload
            }
            points.append((pt_id, vector, payload))

        return self.repository.upsert_points(collection_name, points)

    def search_similar(self, collection_name: str, query: SearchQuery) -> list[SearchResult]:
        return self.repository.search(collection_name, query)
