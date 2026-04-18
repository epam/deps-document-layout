from uuid import uuid4

from deps_document_layout.model import ParsingType
from deps_document_layout.serializers.document_layout import (
    SerializedCell,
    SerializedPoint,
    SerializedTable,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(tables):
    table = tables[FIRST_ELEMENT]

    result = SerializedTable.from_model(table)

    assert result.id == table.id()
    assert result.order == table.order
    assert result.column_count == table.column_count
    assert result.row_count == table.row_count
    assert result.confidence == table.confidence
    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert len(result.polygon) == len(table.polygon)
    assert isinstance(result.cells, list)
    assert isinstance(result.cells[FIRST_ELEMENT], SerializedCell)
    assert len(result.cells) == len(table.cells)


def test_to_dict__success(table_dict):
    page_id = uuid4().hex
    parsing_type = ParsingType.TESSERACT

    result = SerializedTable(**table_dict).to_dict(page_id=page_id, parsing_type=parsing_type)

    assert result["id"] == table_dict["id"]
    assert result["order"] == table_dict["order"]
    assert result["column_count"] == table_dict["columnCount"]
    assert result["row_count"] == table_dict["rowCount"]
    assert result["confidence"] == table_dict["confidence"]
    assert result["page_id"] == page_id
    assert result["parsing_type"] == parsing_type
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(table_dict["polygon"])
    assert isinstance(result["cells"][FIRST_ELEMENT], dict)
    assert len(result["cells"]) == len(table_dict["cells"])
