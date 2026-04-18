from random import uniform

from deps_document_layout.model import Point
from deps_document_layout.serializers.document_layout import SerializedPoint


def test_from_model__success():
    point = Point(x=0.3, y=0.1)
    result = SerializedPoint.from_model(point)

    assert result.x == point.x
    assert result.y == point.y
    assert result.dict(by_alias=True) == {"x": 0.3, "y": 0.1}


def test_to_dict__success():
    x = uniform(0.0, 1.0)
    y = uniform(0.0, 1.0)
    result = SerializedPoint(x=x, y=y).to_dict()

    assert result["x"] == x
    assert result["y"] == y
