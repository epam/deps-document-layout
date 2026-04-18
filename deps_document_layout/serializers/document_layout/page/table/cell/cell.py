from typing import Any, Optional

from pydantic import Field

from deps_document_layout.model import EntityId
from deps_document_layout.model.document_layout import Cell

from ....configured_base_serializer import ConfiguredBaseSerializer
from ....point import SerializedPoint

__all__ = ["SerializedCell"]


class SerializedCell(ConfiguredBaseSerializer):
    content: str
    column_index: int = Field(..., alias="columnIndex")
    column_span: int = Field(..., alias="columnSpan")
    row_index: int = Field(..., alias="rowIndex")
    row_span: int = Field(..., alias="rowSpan")
    kind: Optional[str] = None
    polygon: list[SerializedPoint]
    paragraph_id: Optional[str] = Field(None, alias="paragraphId")

    def to_model(self) -> Cell:
        return Cell(
            content=self.content,
            column_index=self.column_index,
            column_span=self.column_span,
            row_index=self.row_index,
            row_span=self.row_span,
            kind=self.kind,
            polygon=tuple(p.to_model() for p in self.polygon),
            paragraph_id=EntityId(self.paragraph_id) if self.paragraph_id is not None else None,
        )

    @classmethod
    def from_model(cls, cell: Cell) -> "SerializedCell":
        return cls(
            content=cell.content,
            column_index=cell.column_index,
            column_span=cell.column_span,
            row_index=cell.row_index,
            row_span=cell.row_span,
            polygon=[SerializedPoint.from_model(point) for point in cell.polygon],
            kind=cell.kind,
            paragraph_id=cell.paragraph_id() if cell.paragraph_id else None,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "content": self.content,
            "kind": self.kind,
            "column_index": self.column_index,
            "column_span": self.column_span,
            "row_index": self.row_index,
            "row_span": self.row_span,
            "polygon": [point.to_dict() for point in self.polygon],
            "paragraph_id": self.paragraph_id,
        }
