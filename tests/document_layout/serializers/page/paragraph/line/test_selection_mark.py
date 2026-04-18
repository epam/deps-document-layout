from deps_document_layout.serializers.document_layout import (
    SerializedPoint,
    SerializedSelectionMark,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(selection_marks):
    selection_mark = selection_marks[FIRST_ELEMENT]

    result = SerializedSelectionMark.from_model(selection_mark)

    assert result.order == selection_mark.order
    assert result.state == selection_mark.state
    assert result.confidence == selection_mark.confidence

    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert len(result.polygon) == len(selection_mark.polygon)

    assert result.dict(by_alias=True) == {
        "confidence": 0.5,
        "order": 4,
        "polygon": [{"x": 0.2, "y": 0.0}, {"x": 0.3, "y": 0.1}],
        "state": "checked",
    }


def test_to_dict__success(selection_mark_dict):
    result = SerializedSelectionMark(**selection_mark_dict).to_dict()

    assert result["order"] == selection_mark_dict["order"]
    assert result["state"] == selection_mark_dict["state"]
    assert result["confidence"] == selection_mark_dict["confidence"]
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(selection_mark_dict["polygon"])
