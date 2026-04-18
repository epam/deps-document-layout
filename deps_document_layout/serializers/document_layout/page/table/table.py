from typing import Any, Optional

from pydantic import Field

from deps_document_layout.model import EntityId
from deps_document_layout.model.document_layout import Table

from ...configured_base_serializer import ConfiguredBaseSerializer
from ...point import SerializedPoint
from .cell import SerializedCell

__all__ = ["SerializedTable"]


class SerializedTable(ConfiguredBaseSerializer):
    id: str
    order: int
    confidence: Optional[float] = None
    column_count: int = Field(..., alias="columnCount")
    row_count: int = Field(..., alias="rowCount")
    polygon: list[SerializedPoint]
    cells: list[SerializedCell]

    @classmethod
    def from_model(cls, table: Table) -> "SerializedTable":
        return cls(
            id=table.id(),
            order=table.order,
            cells=[SerializedCell.from_model(cell) for cell in table.cells],
            column_count=table.column_count,
            row_count=table.row_count,
            polygon=[SerializedPoint.from_model(point) for point in table.polygon],
            confidence=table.confidence,
        )

    def to_model(self) -> Table:
        return Table(
            id_=EntityId(self.id),
            order=self.order,
            confidence=self.confidence,
            column_count=self.column_count,
            row_count=self.row_count,
            polygon=tuple(p.to_model() for p in self.polygon),
            cells=tuple(cell.to_model() for cell in self.cells),
        )

    def to_dict(self, page_id: str, parsing_type: str) -> dict[str, Any]:
        return {
            "id": self.id,
            "order": self.order,
            "confidence": self.confidence,
            "column_count": self.column_count,
            "row_count": self.row_count,
            "cells": [cell.to_dict() for cell in self.cells],
            "polygon": [point.to_dict() for point in self.polygon],
            "page_id": page_id,
            "parsing_type": parsing_type,
        }
