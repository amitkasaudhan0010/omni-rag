from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.chunking.config import ChunkingConfig
from app.chunking.engine import ChunkingEngine
from app.ingestion.types import (
    DocumentElement,
    ParsedDocument,
)


@pytest.fixture
def sample_document():

    return ParsedDocument(
        document_id=uuid4(),
        tenant_id=uuid4(),
        filename="policy.txt",
        elements=[
            DocumentElement(
                id=str(uuid4()),
                element_type="text",
                content=(
                    "Employees receive paid leave. "
                    "Managers approve leave requests. "
                ) * 150,
                page_number=2,
                section_heading="Leave Policy",
            )
        ],
    )


def test_chunk_generation(sample_document):

    engine = ChunkingEngine()

    chunks = engine.chunk(
        sample_document,
        mode="recursive",
    )

    assert len(chunks) > 0

    assert all(
        chunk.content.strip()
        for chunk in chunks
    )


def test_source_metadata(sample_document):

    engine = ChunkingEngine()

    chunks = engine.chunk(sample_document)

    for chunk in chunks:

        assert (
            chunk.document_id
            == sample_document.document_id
        )

        assert (
            chunk.tenant_id
            == sample_document.tenant_id
        )

        assert chunk.page_number == 2

        assert (
            chunk.section_heading
            == "Leave Policy"
        )


def test_parent_child_relationship(sample_document):

    engine = ChunkingEngine()

    chunks = engine.chunk(
        sample_document,
        mode="parent_child",
    )

    parent_ids = {
        chunk.chunk_id
        for chunk in chunks
        if chunk.chunk_role == "parent"
    }

    children = [
        chunk
        for chunk in chunks
        if chunk.chunk_role == "child"
    ]

    assert parent_ids
    assert children

    assert all(
        child.parent_id in parent_ids
        for child in children
    )


def test_invalid_overlap():

    with pytest.raises(ValidationError):

        ChunkingConfig(
            chunk_size=100,
            chunk_overlap=100,
        )


def test_empty_document(sample_document):

    sample_document.elements = []

    engine = ChunkingEngine()

    assert engine.chunk(sample_document) == []