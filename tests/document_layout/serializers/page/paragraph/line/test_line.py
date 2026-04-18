from deps_document_layout.serializers.document_layout import (
    SerializedBarcode,
    SerializedFormula,
    SerializedLine,
    SerializedPoint,
    SerializedSelectionMark,
    SerializedSignature,
    SerializedWord,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(lines):
    line = lines[FIRST_ELEMENT]

    result = SerializedLine.from_model(line)

    assert result.order == line.order
    assert result.content == line.content
    assert result.confidence == line.confidence

    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert len(result.polygon) == len(line.polygon)

    assert isinstance(result.words, list)
    assert isinstance(result.words[FIRST_ELEMENT], SerializedWord)
    assert len(result.words) == len(line.words)

    assert isinstance(result.signatures, list)
    assert isinstance(result.signatures[FIRST_ELEMENT], SerializedSignature)
    assert len(result.signatures) == len(line.signatures)

    assert isinstance(result.barcodes, list)
    assert isinstance(result.barcodes[FIRST_ELEMENT], SerializedBarcode)
    assert len(result.barcodes) == len(line.barcodes)

    assert isinstance(result.formulas, list)
    assert isinstance(result.formulas[FIRST_ELEMENT], SerializedFormula)
    assert len(result.formulas) == len(line.formulas)

    assert isinstance(result.selection_marks, list)
    assert isinstance(result.selection_marks[FIRST_ELEMENT], SerializedSelectionMark)
    assert len(result.selection_marks) == len(line.selection_marks)


def test_to_dict__without_optional__success(line_dict):
    del line_dict["confidence"]
    result = SerializedLine(**line_dict).to_dict()

    assert result["confidence"] is None


def test_to_dict__with_optional__success(line_dict):
    result = SerializedLine(**line_dict).to_dict()

    assert result["order"] == line_dict["order"]
    assert result["content"] == line_dict["content"]
    assert result["confidence"] == line_dict["confidence"]
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(line_dict["polygon"])

    assert isinstance(result["words"][FIRST_ELEMENT], dict)
    assert len(result["words"]) == len(line_dict["words"])

    assert isinstance(result["selection_marks"][FIRST_ELEMENT], dict)
    assert len(result["selection_marks"]) == len(line_dict["selectionMarks"])

    assert isinstance(result["barcodes"][FIRST_ELEMENT], dict)
    assert len(result["barcodes"]) == len(line_dict["barcodes"])

    assert isinstance(result["formulas"][FIRST_ELEMENT], dict)
    assert len(result["formulas"]) == len(line_dict["formulas"])

    assert isinstance(result["signatures"][FIRST_ELEMENT], dict)
    assert len(result["signatures"]) == len(line_dict["signatures"])
