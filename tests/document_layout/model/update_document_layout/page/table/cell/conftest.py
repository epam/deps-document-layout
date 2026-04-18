import pytest

from deps_document_layout.model import Cell

FIRST_ELEMENT: int = 0


@pytest.fixture
def cell(table, cell_update_data) -> Cell:
    return table._cells[cell_update_data.row_index, cell_update_data.column_index]
