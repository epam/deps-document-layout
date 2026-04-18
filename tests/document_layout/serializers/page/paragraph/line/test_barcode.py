from deps_document_layout.serializers.document_layout import (
    SerializedBarcode,
    SerializedPoint,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(barcodes):
    barcode = barcodes[FIRST_ELEMENT]

    result = SerializedBarcode.from_model(barcode)

    assert result.order == barcode.order
    assert result.value == barcode.value
    assert result.kind == barcode.kind
    assert result.confidence == barcode.confidence
    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert len(result.polygon) == len(barcode.polygon)
    assert result.dict(by_alias=True) == {
        "confidence": 0.5,
        "kind": "kind",
        "order": 8,
        "polygon": [{"x": 0.2, "y": 0.0}, {"x": 0.3, "y": 0.1}],
        "value": "barcode1",
    }


def test_to_dict__success(barcode_dict):
    result = SerializedBarcode(**barcode_dict).to_dict()

    assert result["order"] == barcode_dict["order"]
    assert result["value"] == barcode_dict["value"]
    assert result["kind"] == barcode_dict["kind"]
    assert result["confidence"] == barcode_dict["confidence"]
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(barcode_dict["polygon"])
