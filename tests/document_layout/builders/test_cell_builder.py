import pytest

from deps_document_layout.model import CellBuilder, Point


def test_cell_builder():
    content = "content"
    column_index = 1
    column_span = 1
    row_index = 1
    row_span = 1
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))
    kind = "kind"

    cell = (
        CellBuilder()
        .with_content(content)
        .with_column_index(column_index)
        .with_column_span(column_span)
        .with_row_index(row_index)
        .with_row_span(row_span)
        .with_polygon(polygon)
        .with_kind(kind)
        .build()
    )

    assert cell.content == content
    assert cell.column_index == column_index
    assert cell.column_span == column_span
    assert cell.row_index == row_index
    assert cell.row_span == row_span
    assert cell.polygon == polygon
    assert cell.kind == kind

    order = 1
    confidence = 0.7
    role = "role"

    with pytest.raises(AttributeError):
        (
            CellBuilder()
            .with_paragraph_content()
            .with_column_index(column_index)
            .with_column_span(column_span)
            .with_row_index(row_index)
            .with_row_span(row_span)
            .with_kind(kind)
            .with_order(order)
            .with_content(content)
            .with_confidence(confidence)
            .with_role(role)
            .with_polygon(polygon)
            .build()
        )


def test_cell_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        CellBuilder().with_cell()
