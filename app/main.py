from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging import setup_logging, get_logger
from app.core.lifespan import lifespan

from app.api.router import api_router

from app.vector_store.router import router as retrieval_router

setup_logging()

logger = get_logger(__name__)


app = FastAPI(

    title=settings.APP_NAME,

    version=settings.APP_VERSION,

    description=(
        "Enterprise Multimodal RAG Platform "
        "for intelligent document processing "
        "and AI-powered knowledge retrieval."
    ),

    debug=settings.DEBUG,

    lifespan=lifespan

)


# CORS configuration

app.add_middleware(

    CORSMiddleware,

    allow_origins=settings.ALLOWED_ORIGINS,

    allow_credentials=True,

    allow_methods=["GET", "POST", "PUT", "DELETE"],

    allow_headers=["Authorization", "Content-Type"]

)


# API versioning

app.include_router(
    retrieval_router,
    prefix="/api/v1",
)

app.include_router(

    api_router,

    prefix=settings.API_V1_PREFIX

)


@app.get("/", tags=["Root"])
async def root():

    return {

        "message": "Welcome to OmniRAG API",

        "application": settings.APP_NAME,

        "version": settings.APP_VERSION

    }