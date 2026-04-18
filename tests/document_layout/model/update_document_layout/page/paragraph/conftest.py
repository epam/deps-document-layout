import pytest

from deps_document_layout.model import Paragraph


@pytest.fixture
def paragraph(page, paragraph_id) -> Paragraph:
    return page.paragraph_of_id(paragraph_id)
