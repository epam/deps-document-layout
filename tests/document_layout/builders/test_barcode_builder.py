import pytest

from deps_document_layout.model import BarcodeBuilder, Point


def test_barcode_builder():
    order = 8
    value = "value"
    kind = "kind"
    confidence = 0.4
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))

    barcode = (
        BarcodeBuilder()
        .with_order(order)
        .with_value(value)
        .with_kind(kind)
        .with_confidence(confidence)
        .with_polygon(polygon)
        .build()
    )

    assert barcode.order == order
    assert barcode.value == value
    assert barcode.kind == kind
    assert barcode.confidence == confidence
    assert barcode.polygon == polygon


def test_barcode_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        BarcodeBuilder().with_formula()
