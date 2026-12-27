from uuid import UUID

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.vector_store.models import VectorChunk


class VectorRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def insert_batch(
        self,
        rows: list[VectorChunk],
    ) -> None:
        self.session.add_all(rows)
        await self.session.flush()

    async def search(
        self,
        tenant_id: UUID,
        query_vector: list[float],
        model_name: str,
        model_version: str,
        top_k: int = 5,
        document_ids: list[UUID] | None = None,
    ):
        distance = VectorChunk.embedding.cosine_distance(
            query_vector
        )

        stmt = (
            select(
                VectorChunk,
                distance.label("distance"),
            )
            .where(
                VectorChunk.tenant_id == tenant_id,
                VectorChunk.model_name == model_name,
                VectorChunk.model_version == model_version,
                VectorChunk.embedding.is_not(None),
            )
        )

        if document_ids is not None:
            stmt = stmt.where(
                VectorChunk.document_id.in_(document_ids)
            )

        stmt = (
            stmt.order_by(distance)
            .limit(top_k)
        )

        result = await self.session.execute(stmt)

        return result.all()

    async def get_parent(
        self,
        tenant_id: UUID,
        document_id: UUID,
        parent_id: UUID,
        model_name: str,
        model_version: str,
    ):
        stmt = select(VectorChunk).where(
            VectorChunk.tenant_id == tenant_id,
            VectorChunk.document_id == document_id,
            VectorChunk.chunk_id == parent_id,
            VectorChunk.model_name == model_name,
            VectorChunk.model_version == model_version,
        )

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def delete_document(
        self,
        tenant_id: UUID,
        document_id: UUID,
    ) -> None:
        stmt = delete(VectorChunk).where(
            VectorChunk.tenant_id == tenant_id,
            VectorChunk.document_id == document_id,
        )

        await self.session.execute(stmt)