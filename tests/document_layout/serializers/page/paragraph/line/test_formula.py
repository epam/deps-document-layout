from deps_document_layout.serializers.document_layout import (
    SerializedFormula,
    SerializedPoint,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(formulas):
    formula = formulas[FIRST_ELEMENT]

    result = SerializedFormula.from_model(formula)

    assert result.order == formula.order
    assert result.value == formula.value
    assert result.kind == formula.kind
    assert result.confidence == formula.confidence

    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert len(result.polygon) == len(formula.polygon)

    assert result.dict(by_alias=True) == {
        "confidence": 0.5,
        "kind": "kind",
        "order": 12,
        "polygon": [{"x": 0.2, "y": 0.0}, {"x": 0.3, "y": 0.1}],
        "value": "formula1",
    }


def test_to_dict__success(formula_dict):
    result = SerializedFormula(**formula_dict).to_dict()

    assert result["order"] == formula_dict["order"]
    assert result["value"] == formula_dict["value"]
    assert result["kind"] == formula_dict["kind"]
    assert result["confidence"] == formula_dict["confidence"]
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(formula_dict["polygon"])
