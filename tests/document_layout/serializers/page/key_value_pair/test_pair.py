from uuid import uuid4

from deps_document_layout.model import ParsingType
from deps_document_layout.serializers.document_layout import (
    SerializedKeyValuePair,
    SerializedKeyValuePairElement,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(key_value_pairs_with_paragraphs):
    kvp = key_value_pairs_with_paragraphs[FIRST_ELEMENT]

    result = SerializedKeyValuePair.from_model(kvp)

    assert result.id == kvp.id()
    assert result.order == kvp.order
    assert result.confidence == kvp.confidence
    assert isinstance(result.key, SerializedKeyValuePairElement)
    assert isinstance(result.value, SerializedKeyValuePairElement)
    assert result.dict(by_alias=True) == {
        "id": kvp.id(),
        "confidence": kvp.confidence,
        "key": {
            "content": kvp.key.content,
            "polygon": [
                {"x": kvp.key.polygon[0].x, "y": kvp.key.polygon[0].y},
                {"x": kvp.key.polygon[1].x, "y": kvp.key.polygon[1].y},
            ],
            "paragraphId": None,
        },
        "order": kvp.order,
        "value": {
            "content": kvp.value.content,
            "polygon": [
                {"x": kvp.value.polygon[0].x, "y": kvp.value.polygon[0].y},
                {"x": kvp.value.polygon[1].x, "y": kvp.value.polygon[1].y},
            ],
            "paragraphId": kvp.value.paragraph_id(),
        },
    }


def test_to_dict__without_value__success(key_value_pair_dict):
    del key_value_pair_dict["value"]
    result = SerializedKeyValuePair(**key_value_pair_dict).to_dict(
        page_id=uuid4().hex,
        parsing_type=ParsingType.TESSERACT,
    )

    assert result["value"] is None


def test_to_dict__with_value__success(key_value_pair_dict):
    page_id = uuid4().hex
    parsing_type = ParsingType.TESSERACT

    result = SerializedKeyValuePair(**key_value_pair_dict).to_dict(page_id=page_id, parsing_type=parsing_type)

    assert result["id"] == key_value_pair_dict["id"]
    assert result["order"] == key_value_pair_dict["order"]
    assert result["confidence"] == key_value_pair_dict["confidence"]
    assert result["page_id"] == page_id
    assert result["parsing_type"] == parsing_type
    assert result["key"]
    assert result["value"]
    assert isinstance(result["key"], dict)
    assert isinstance(result["value"], dict)
