from deps_document_layout.model import Point
from deps_document_layout.model.document_layout import KeyValuePairElement
from deps_document_layout.serializers.document_layout import (
    SerializedKeyValuePairElement,
    SerializedPoint,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success():
    element = KeyValuePairElement(content="key1", polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)))

    result = SerializedKeyValuePairElement.from_model(element)

    assert result.content == element.content
    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert result.dict(by_alias=True) == {
        "content": "key1",
        "polygon": [{"x": 0.2, "y": 0.0}, {"x": 0.3, "y": 0.1}],
        "paragraphId": element.paragraph_id() if element.paragraph_id else None,
    }


def test_to_dict__success(key_value_pair_element_dict):
    result = SerializedKeyValuePairElement(**key_value_pair_element_dict).to_dict()

    assert result["content"] == key_value_pair_element_dict["content"]
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(key_value_pair_element_dict["polygon"])
    assert result["paragraph_id"] == key_value_pair_element_dict["paragraphId"]
