import uuid
from typing import Any
from qdrant_client import QdrantClient
from qdrant_client.http import models as rest_models
from app.core.config import settings
from app.vector_store.schemas import SearchQuery, SearchResult, VectorPayload


class QdrantRepository:

    def __init__(self, url: str = settings.QDRANT_URL):
        self.url = url
        self.client = QdrantClient(url=url)

    def create_collection_if_not_exists(self, collection_name: str, vector_size: int = 384) -> bool:
        collections = self.client.get_collections().collections
        exists = any(c.name == collection_name for c in collections)
        if not exists:
            self.client.create_collection(
                collection_name=collection_name,
                vectors_config=rest_models.VectorParams(
                    size=vector_size,
                    distance=rest_models.Distance.COSINE
                )
            )
            return True
        return False

    def upsert_points(self, collection_name: str, points: list[tuple[uuid.UUID, list[float], dict[str, Any]]]) -> bool:
        qdrant_points = [
            rest_models.PointStruct(
                id=str(pt_id),
                vector=vector,
                payload=payload
            )
            for pt_id, vector, payload in points
        ]
        self.client.upsert(
            collection_name=collection_name,
            points=qdrant_points
        )
        return True

    def search(self, collection_name: str, query: SearchQuery) -> list[SearchResult]:
        filter_conditions = [
            rest_models.FieldCondition(
                key="tenant_id",
                match=rest_models.MatchValue(value=str(query.tenant_id))
            )
        ]
        if query.filter_document_id:
            filter_conditions.append(
                rest_models.FieldCondition(
                    key="document_id",
                    match=rest_models.MatchValue(value=str(query.filter_document_id))
                )
            )

        query_filter = rest_models.Filter(must=filter_conditions)

        if hasattr(self.client, "query_points"):
            response = self.client.query_points(
                collection_name=collection_name,
                query=query.query_vector,
                query_filter=query_filter,
                limit=query.limit,
                score_threshold=query.score_threshold
            )
            hits = response.points
        else:
            hits = self.client.search(
                collection_name=collection_name,
                query_vector=query.query_vector,
                query_filter=query_filter,
                limit=query.limit,
                score_threshold=query.score_threshold
            )

        results = []
        for hit in hits:
            payload = hit.payload or {}
            results.append(
                SearchResult(
                    id=uuid.UUID(str(hit.id)),
                    score=hit.score,
                    payload=VectorPayload(**payload)
                )
            )
        return results
