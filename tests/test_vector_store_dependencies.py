import asyncio
from uuid import uuid4

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from app.api.dependencies import get_current_tenant_id
from app.vector_store.schemas import RetrievalRequest
from app.vector_store.service import RetrievalService


def test_current_tenant_id_comes_from_required_header():
    app = FastAPI()

    @app.get("/tenant")
    async def current_tenant(
        tenant_id=Depends(get_current_tenant_id),
    ):
        return {"tenant_id": str(tenant_id)}

    client = TestClient(app)
    tenant_id = uuid4()

    response = client.get(
        "/tenant",
        headers={"X-Tenant-ID": str(tenant_id)},
    )

    assert response.status_code == 200
    assert response.json() == {"tenant_id": str(tenant_id)}
    assert client.get("/tenant").status_code == 422


def test_retrieval_supports_synchronous_embedding_service():
    class EmbeddingService:
        def embed_query(self, query):
            assert query == "hello"
            return [0.1] * 384

    class Repository:
        async def search(
            self,
            tenant_id,
            query_vector,
            model_name,
            model_version,
            top_k,
            document_ids,
        ):
            assert len(query_vector) == 384
            assert model_name == "model"
            assert model_version == "v1"
            return []

    service = RetrievalService(
        repository=Repository(),
        embedding_service=EmbeddingService(),
        model_name="model",
        model_version="v1",
    )

    response = asyncio.run(
        service.retrieve(
            tenant_id=uuid4(),
            request=RetrievalRequest(query="hello"),
        )
    )

    assert response.count == 0
    assert response.results == []
