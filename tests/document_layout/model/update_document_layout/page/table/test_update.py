from deps_document_layout.constants import DEFAULT_CONFIDENCE

FIRST_ELEMENT: int = 0


def test_update__updated(table, cells_to_update):
    table.update_cells(cells_to_update)

    assert table.confidence == DEFAULT_CONFIDENCE


def test_get_paragraph_update_data__gotten(table, cells_to_update, paragraph_id):
    table.update_cells(cells_to_update)

    [(paragraph_id_to_update, content)] = table.get_paragraph_update_data(cells_to_update)

    assert paragraph_id_to_update == paragraph_id
    assert content == cells_to_update[FIRST_ELEMENT].content
