from random import randint
from uuid import uuid4

from deps_document_layout.model import Dimension
from deps_document_layout.serializers.document_layout import SerializedDimension


def test_from_model__success():
    dimension = Dimension(width=10, height=10, unit="unit")
    result = SerializedDimension.from_model(dimension)

    assert result.width == dimension.width
    assert result.height == dimension.height
    assert result.unit == dimension.unit
    assert result.dict(by_alias=True) == {"height": 10, "unit": "unit", "width": 10}


def test_to_dict__success():
    width = randint(1, 100)
    height = randint(1, 100)
    unit = uuid4().hex
    result = SerializedDimension(width=width, height=height, unit=unit).to_dict()

    assert result["width"] == width
    assert result["height"] == height
    assert result["unit"] == unit
