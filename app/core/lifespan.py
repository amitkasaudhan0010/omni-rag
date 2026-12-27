from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.logging import get_logger


logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting OmniRAG application")

    # Future:
    # Initialize database connections
    # Initialize Redis
    # Initialize Qdrant client
    # Initialize monitoring

    yield

    # Future:
    # Close database connections
    # Close Redis connections
    # Close Qdrant client

    logger.info("Shutting down OmniRAG application")