import pytest

from deps_document_layout.exceptions import ParagraphNotFoundError
from deps_document_layout.model import EntityId


def test_update_paragraph__wrong_paragraph_id__error(page, lines_to_update):
    with pytest.raises(ParagraphNotFoundError):
        page.update_paragraph(paragraph_id=EntityId(), lines_to_update=lines_to_update)
