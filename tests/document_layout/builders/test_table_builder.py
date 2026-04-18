import pytest

from deps_document_layout.model import Point, TableBuilder


def test_table_builder(cells):
    order = 1
    confidence = 0.8
    column_count = 2
    row_count = 2
    polygon = (Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))

    table_builder = (
        TableBuilder()
        .with_order(order)
        .with_confidence(confidence)
        .with_column_count(column_count)
        .with_row_count(row_count)
        .with_polygon(polygon)
    )

    for cell in cells:
        table_builder = (
            table_builder.with_cell()
            .with_content(cell.content)
            .with_column_index(cell.column_index)
            .with_column_span(cell.column_span)
            .with_row_index(cell.row_index)
            .with_row_span(cell.row_span)
            .with_polygon(cell.polygon)
            .with_kind(cell.kind)
        )

    table = table_builder.build()

    assert table.order == order
    assert table.confidence == confidence
    assert table.column_count == column_count
    assert table.row_count == row_count
    assert table.polygon == polygon
    assert table.cells == cells


def test_table_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        TableBuilder().with_table()
