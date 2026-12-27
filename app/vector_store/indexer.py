from uuid import UUID

from app.vector_store.models import VectorChunk
from app.vector_store.repository import VectorRepository


class VectorIndexer:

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

    async def index_document(
        self,
        tenant_id: UUID,
        document_id: UUID,
        chunks: list,
    ) -> int:

        if any(
            c.tenant_id != tenant_id
            or c.document_id != document_id
            for c in chunks
        ):
            raise ValueError("Chunk scope mismatch")

        records = await self.embedding_service.embed_chunks(
            chunks
        )

        embeddings = {
            record.chunk_id: record.vector
            for record in records
        }

        rows = []

        for chunk in chunks:

            vector = embeddings.get(chunk.chunk_id)

            if chunk.chunk_role != "parent":
                if vector is None or len(vector) != 384:
                    raise ValueError(
                        "Missing or invalid embedding"
                    )

            rows.append(
                VectorChunk(
                    chunk_id=chunk.chunk_id,
                    document_id=document_id,
                    tenant_id=tenant_id,
                    parent_id=chunk.parent_id,
                    content=chunk.content,
                    chunk_role=chunk.chunk_role,
                    model_name=self.model_name,
                    model_version=self.model_version,
                    embedding=vector,
                    filename=chunk.filename,
                    page_number=chunk.page_number,
                    extra_metadata=chunk.metadata or {},
                )
            )

        await self.repository.delete_document(
            tenant_id=tenant_id,
            document_id=document_id,
        )

        await self.repository.insert_batch(rows)

        return len(rows)