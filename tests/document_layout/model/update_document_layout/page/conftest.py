import pytest

from deps_document_layout.model import Page


@pytest.fixture
def page(full_document_layout, page_id) -> Page:
    return full_document_layout.page_of_id(page_id)
