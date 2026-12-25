from fastapi import APIRouter, HTTPException, status
from app.vector_store.service import VectorStoreService
from app.vector_store.schemas import SearchQuery, SearchResult

router = APIRouter(
    prefix="/vector-store",
    tags=["Vector Store"]
)

vector_service = VectorStoreService()


@router.post("/search", response_model=list[SearchResult])
async def search_vectors(collection_name: str, query: SearchQuery):
    try:
        return vector_service.search_similar(collection_name, query)
    except Exception as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(error)
        )
