from fastapi import APIRouter, Depends
from uuid import UUID

from app.vector_store.schemas import (
    RetrievalRequest,
    RetrievalResponse,
)
from app.vector_store.service import RetrievalService

from app.api.dependencies import (
    get_current_tenant_id,
    get_retrieval_service,
)

router = APIRouter(
    prefix="/retrieval",
    tags=["Retrieval"],
)


@router.post(
    "/search",
    response_model=RetrievalResponse,
)
async def search_documents(
    request: RetrievalRequest,
    tenant_id: UUID = Depends(get_current_tenant_id),
    service: RetrievalService = Depends(
        get_retrieval_service
    ),
):
    return await service.retrieve(
        tenant_id=tenant_id,
        request=request,
    )