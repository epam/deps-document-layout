from deps_document_layout.constants import DEFAULT_CONFIDENCE
from deps_document_layout.model import Style


def test_create_updated__ok(line, line_update_data):
    new_line = line.create_updated(line_update_data)

    assert new_line is not line
    assert new_line.order == line.order
    assert new_line.content == line_update_data.content
    assert new_line.polygon == line_update_data.polygon
    assert new_line.confidence == 1.0
    assert not new_line.selection_marks
    assert not new_line.barcodes
    assert not new_line.formulas
    assert not new_line.signatures
    for order, (new_word, new_word_content) in enumerate(zip(new_line.words, line_update_data.content.split())):
        assert new_word.content == new_word_content
        assert new_word.confidence == DEFAULT_CONFIDENCE
        assert new_word.order == order
        assert new_word.polygon == ()
        assert new_word.style == Style()


def test_create_updated__empty_polygon__polygon_not_updated(line, line_update_data_with_empty_polygon):
    new_line = line.create_updated(line_update_data_with_empty_polygon)

    assert new_line.content == line_update_data_with_empty_polygon.content
    assert new_line.polygon == line.polygon
