import pytest

from deps_document_layout.exceptions import PageNotFoundError


def test_update_table__no_error(full_document_layout, page_id, table_id, cells_to_update):
    full_document_layout.update_table(page_id=page_id, table_id=table_id, cells_to_update=cells_to_update)


def test_update_table__wrong_page_id__error(full_document_layout, table_id, cells_to_update):
    with pytest.raises(PageNotFoundError):
        full_document_layout.update_table(
            page_id="wrong page id",
            table_id=table_id,
            cells_to_update=cells_to_update,
        )
