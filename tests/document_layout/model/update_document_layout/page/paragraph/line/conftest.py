import pytest

from deps_document_layout.model import Line

FIRST_ELEMENT: int = 0


@pytest.fixture
def line(paragraph) -> Line:
    return paragraph.lines[FIRST_ELEMENT]
