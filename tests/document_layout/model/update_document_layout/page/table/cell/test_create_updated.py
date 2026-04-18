from deps_document_layout.model import Cell, CellUpdateData


def test_create_updated__ok(cell: Cell, cell_update_data: CellUpdateData):
    new_cell = cell.create_updated(cell_update_data)

    assert new_cell.content == cell_update_data.content
    assert new_cell.column_index == cell.column_index
    assert new_cell.column_span == cell.column_span
    assert new_cell.row_index == cell.row_index
    assert new_cell.row_span == cell.row_span
    assert new_cell.polygon == cell.polygon
    assert new_cell.kind == cell.kind
    assert new_cell.paragraph_id == cell.paragraph_id
