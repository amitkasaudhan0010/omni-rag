from fastapi import APIRouter

from app.api.routes import health, documents
from app.vector_store import router as vector_store_router


api_router = APIRouter()

api_router.include_router(health.router)
api_router.include_router(documents.router)
api_router.include_router(vector_store_router.router)