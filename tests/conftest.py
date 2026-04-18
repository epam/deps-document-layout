from uuid import uuid4

import pytest

from deps_document_layout.model import DocumentLayout, DocumentLayoutFactory


@pytest.fixture
def tenant_id() -> str:
    return uuid4().hex


@pytest.fixture
def document_layout_id() -> str:
    return uuid4().hex


@pytest.fixture
def document_layout(document_layout_id, tenant_id) -> DocumentLayout:
    return DocumentLayoutFactory.make_document_layout(
        id_=document_layout_id,
        tenant_id=tenant_id,
    )
