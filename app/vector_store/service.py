import asyncio
from uuid import UUID

from app.vector_store.repository import VectorRepository
from app.vector_store.schemas import (
    RetrievalRequest,
    RetrievalResult,
    RetrievalResponse,
)


class RetrievalService:

    def __init__(
        self,
        repository: VectorRepository,
        embedding_service,
        model_name: str,
        model_version: str,
    ):
        self.repository = repository
        self.embedding_service = embedding_service
        self.model_name = model_name
        self.model_version = model_version

    async def retrieve(
        self,
        tenant_id: UUID,
        request: RetrievalRequest,
    ) -> RetrievalResponse:

        query_vector = await asyncio.to_thread(
            self.embedding_service.embed_query,
            request.query,
        )

        if len(query_vector) != 384:
            raise ValueError("Expected a 384-dimensional vector")

        rows = await self.repository.search(
            tenant_id=tenant_id,
            query_vector=query_vector,
            model_name=self.model_name,
            model_version=self.model_version,
            top_k=request.top_k,
            document_ids=request.document_ids,
        )

        results = []

        for chunk, distance in rows:

            similarity = 1.0 - float(distance)

            if similarity < request.min_similarity:
                continue

            parent_content = None

            if chunk.parent_id is not None:
                parent = await self.repository.get_parent(
                    tenant_id=tenant_id,
                    document_id=chunk.document_id,
                    parent_id=chunk.parent_id,
                    model_name=self.model_name,
                    model_version=self.model_version,
                )

                if parent is not None:
                    parent_content = parent.content

            results.append(
                RetrievalResult(
                    chunk_id=chunk.chunk_id,
                    document_id=chunk.document_id,
                    content=chunk.content,
                    similarity=similarity,
                    filename=chunk.filename,
                    page_number=chunk.page_number,
                    parent_content=parent_content,
                    metadata=chunk.extra_metadata or {},
                )
            )

        return RetrievalResponse(
            query=request.query,
            results=results,
            count=len(results),
        )