from typing import Any, Optional

from .....shared import EntityId, Polygon
from ..builder import BasePageElementBuilder
from ..table_abstract_builder import AbstractTableBuilder
from .cell import Cell, CellBuilder
from .table import Table

__all__ = ["TableBuilder"]


class TableBuilder(BasePageElementBuilder, AbstractTableBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._column_count: Optional[int] = None
        self._row_count: Optional[int] = None
        self._confidence: Optional[float] = None
        self._polygon: Optional[Polygon] = None
        self._cells: list[Cell] = []

    def with_confidence(self, confidence: float) -> "TableBuilder":
        if self._confidence is None:
            self._confidence = confidence
        else:
            raise RuntimeError("Table confidence is already defined.")

        return self

    def with_polygon(self, polygon: Polygon) -> "TableBuilder":
        if self._polygon is None:
            self._polygon = polygon
        else:
            raise RuntimeError("Table polygon is already defined.")

        return self

    def with_column_count(self, column_count: int) -> "TableBuilder":
        if self._column_count is None:
            self._column_count = column_count
        else:
            raise RuntimeError("Table column count is already defined.")

        return self

    def with_row_count(self, row_count: int) -> "TableBuilder":
        if self._row_count is None:
            self._row_count = row_count
        else:
            raise RuntimeError("Table row count is already defined.")

        return self

    def with_cell(self) -> "TableBuilder._CellBuilder":
        return self._CellBuilder(parent=self)

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Table:
        return Table(
            id_=EntityId() if self._id is None else self._id,
            order=self._order,
            column_count=self._column_count,
            row_count=self._row_count,
            confidence=self._confidence,
            polygon=self._polygon,
            cells=tuple(self._cells),
        )

    class _CellBuilder(CellBuilder):
        def _add_to_parent(self) -> None:
            self._parent._cells.append(self._build())
