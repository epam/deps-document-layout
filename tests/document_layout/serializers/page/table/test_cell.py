from deps_document_layout.serializers.document_layout import (
    SerializedCell,
    SerializedPoint,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(cells):
    cell = cells[FIRST_ELEMENT]

    result = SerializedCell.from_model(cell)

    assert result.content == cell.content
    assert result.column_index == cell.column_index
    assert result.row_index == cell.row_index
    assert result.column_span == cell.column_span
    assert result.row_span == cell.row_span
    assert result.kind == cell.kind
    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert len(result.polygon) == len(cell.polygon)
    assert result.dict(by_alias=True) == {
        "columnIndex": 1,
        "columnSpan": 1,
        "content": "cell1",
        "kind": "kind",
        "polygon": [{"x": 0.2, "y": 0.0}, {"x": 0.3, "y": 0.1}],
        "rowIndex": 1,
        "rowSpan": 1,
        "paragraphId": cell.paragraph_id() if cell.paragraph_id else None,
    }


def test_to_dict__success(cell_dict):
    result = SerializedCell(**cell_dict).to_dict()

    assert result["content"] == cell_dict["content"]
    assert result["column_index"] == cell_dict["columnIndex"]
    assert result["row_index"] == cell_dict["rowIndex"]
    assert result["column_span"] == cell_dict["columnSpan"]
    assert result["row_span"] == cell_dict["rowSpan"]
    assert result["kind"] == cell_dict["kind"]
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(cell_dict["polygon"])
    assert result["paragraph_id"] == cell_dict["paragraphId"]
