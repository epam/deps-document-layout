import pytest

from deps_document_layout.model import Point, SignatureBuilder


def test_signature_builder():
    order = 8
    value = "value"
    confidence = 0.4
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))

    signature = (
        SignatureBuilder().with_order(order).with_value(value).with_confidence(confidence).with_polygon(polygon).build()
    )

    assert signature.order == order
    assert signature.value == value
    assert signature.confidence == confidence
    assert signature.polygon == polygon


def test_signature_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        SignatureBuilder().with_formula()
