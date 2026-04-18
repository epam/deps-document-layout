import pytest

from deps_document_layout.model import FormulaBuilder, Point


def test_formula_builder():
    order = 8
    value = "value"
    kind = "kind"
    confidence = 0.4
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))

    formula = (
        FormulaBuilder()
        .with_order(order)
        .with_value(value)
        .with_kind(kind)
        .with_confidence(confidence)
        .with_polygon(polygon)
        .build()
    )

    assert formula.order == order
    assert formula.value == value
    assert formula.kind == kind
    assert formula.confidence == confidence
    assert formula.polygon == polygon


def test_formula_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        FormulaBuilder().with_formula()
