import pytest

from deps_document_layout.constants import DEFAULT_CONFIDENCE
from deps_document_layout.exceptions import TableNotFoundError
from deps_document_layout.model import EntityId, Style

FIRST_ELEMENT: int = 0


def test_update_table__wrong_table_id__error(page, cells_to_update):
    with pytest.raises(TableNotFoundError):
        page.update_table(table_id=EntityId(), cells_to_update=cells_to_update)


def test_update_table__paragraph_updated(page, table_id, cells_to_update, paragraph_id, cell_update_data):
    page.update_table(table_id=table_id, cells_to_update=cells_to_update)

    updated_paragraph = page.paragraph_of_id(paragraph_id)
    assert updated_paragraph.content == cell_update_data.content
    [updated_line] = updated_paragraph.lines
    assert updated_line.content == cell_update_data.content
    assert updated_line.confidence == DEFAULT_CONFIDENCE
    assert updated_line.selection_marks == ()
    assert updated_line.barcodes == ()
    assert updated_line.formulas == ()
    assert updated_line.signatures == ()
    for order, (word, new_word_content) in enumerate(zip(updated_line.words, cell_update_data.content.split())):
        assert word.content == new_word_content
        assert word.order == order
        assert word.confidence == DEFAULT_CONFIDENCE
        assert word.polygon == ()
        assert word.style == Style()
