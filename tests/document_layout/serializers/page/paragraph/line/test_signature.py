from deps_document_layout.serializers.document_layout import (
    SerializedPoint,
    SerializedSignature,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(signatures):
    signature = signatures[FIRST_ELEMENT]

    result = SerializedSignature.from_model(signature)

    assert result.order == signature.order
    assert result.value == signature.value
    assert result.confidence == signature.confidence
    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert len(result.polygon) == len(signature.polygon)
    assert result.dict(by_alias=True) == {
        "confidence": 0.5,
        "order": 16,
        "polygon": [{"x": 0.2, "y": 0.0}, {"x": 0.3, "y": 0.1}],
        "value": "signature1",
    }


def test_to_dict__success(signature_dict):
    result = SerializedSignature(**signature_dict).to_dict()

    assert result["order"] == signature_dict["order"]
    assert result["value"] == signature_dict["value"]
    assert result["confidence"] == signature_dict["confidence"]
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(signature_dict["polygon"])
