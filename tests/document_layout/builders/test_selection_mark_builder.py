import pytest

from deps_document_layout.model import Point, SelectionMarkBuilder


def test_selection_mark_builder():
    order = 8
    state = "state"
    confidence = 0.4
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))

    selection_mark = (
        SelectionMarkBuilder()
        .with_order(order)
        .with_state(state)
        .with_confidence(confidence)
        .with_polygon(polygon)
        .build()
    )

    assert selection_mark.order == order
    assert selection_mark.state == state
    assert selection_mark.confidence == confidence
    assert selection_mark.polygon == polygon


def test_selection_mark_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        SelectionMarkBuilder().with_formula()
