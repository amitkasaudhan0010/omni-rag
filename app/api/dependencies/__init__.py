from functools import lru_cache
from uuid import UUID

from fastapi import Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.database import get_db
from app.embeddings.config import EmbeddingConfig
from app.embeddings.factory import create_embedding_provider
from app.embeddings.service import EmbeddingService
from app.vector_store.repository import VectorRepository
from app.vector_store.service import RetrievalService


@lru_cache(maxsize=1)
def get_embedding_service() -> EmbeddingService:
    config = EmbeddingConfig()
    provider = create_embedding_provider(config)
    return EmbeddingService(provider, config)


def get_current_tenant_id(
    tenant_id: UUID = Header(..., alias="X-Tenant-ID"),
) -> UUID:
    return tenant_id


def get_retrieval_service(
    db: AsyncSession = Depends(get_db),
    embedding_service: EmbeddingService = Depends(get_embedding_service),
) -> RetrievalService:
    return RetrievalService(
        repository=VectorRepository(db),
        embedding_service=embedding_service,
        model_name=embedding_service.config.model_name,
        model_version=embedding_service.config.model_version,
    )
