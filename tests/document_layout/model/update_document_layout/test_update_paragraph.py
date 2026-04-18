import pytest

from deps_document_layout.exceptions import PageNotFoundError


def test_update_paragraph__no_error(full_document_layout, page_id, paragraph_id, lines_to_update):
    full_document_layout.update_paragraph(page_id=page_id, paragraph_id=paragraph_id, lines_to_update=lines_to_update)


def test_update_paragraph__wrong_page_id__error(full_document_layout, paragraph_id, lines_to_update):
    with pytest.raises(PageNotFoundError):
        full_document_layout.update_paragraph(
            page_id="wrong page id",
            paragraph_id=paragraph_id,
            lines_to_update=lines_to_update,
        )
