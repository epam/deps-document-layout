from typing import Optional

from deps_document_layout.constants import DEFAULT_CONFIDENCE

from .....shared import EntityId, Guard, ImmutableCheck, Polygon, RangeCheck
from ..base_page_element import BasePageElement
from .cell import Cell, CellUpdateData

__all__ = ["Table"]

RowIndex = int
ColumnIndex = int


class Table(BasePageElement):
    confidence = Guard[float](float, RangeCheck(min_value=0, max_value=1))
    column_count = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=1))
    row_count = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=1))
    polygon = Guard[Polygon](tuple, ImmutableCheck())

    def __init__(
        self,
        id_: EntityId,
        order: int,
        cells: tuple[Cell, ...],
        column_count: int,
        row_count: int,
        polygon: Polygon,
        confidence: Optional[float] = None,
    ) -> None:
        super().__init__(id_=id_, order=order)
        self.column_count = column_count
        self.row_count = row_count
        self.polygon = polygon

        if confidence is not None:
            self.confidence = confidence

        self._cells: dict[tuple[RowIndex, ColumnIndex], Cell] = {(c.row_index, c.column_index): c for c in cells}

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.id == other.id

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.id = }, "
            f"{self.order = }, "
            f"{self.cells = }, "
            f"{self.confidence = }, "
            f"{self.column_count = }, "
            f"{self.row_count = }, "
            f"{self.polygon = }"
        )

    @property
    def cells(self) -> tuple[Cell, ...]:
        return tuple(self._cells.values())

    def clone(self, paragraph_map: dict[EntityId, EntityId]) -> "Table":
        return self.__class__(
            id_=EntityId(),
            order=self.order,
            cells=tuple(cell.clone(paragraph_map) for cell in self.cells),
            column_count=self.column_count,
            row_count=self.row_count,
            polygon=self.polygon,
            confidence=self.confidence,
        )

    def update_cells(self, cells_to_update: list[CellUpdateData]) -> None:
        self.confidence = DEFAULT_CONFIDENCE
        for cell_to_update in cells_to_update:
            new_cell = self._cells[cell_to_update.row_index, cell_to_update.column_index].create_updated(cell_to_update)
            self._cells[cell_to_update.row_index, cell_to_update.column_index] = new_cell

    def get_paragraph_update_data(self, cells_to_update: list[CellUpdateData]) -> list[tuple[EntityId, str]]:
        paragraph_update_data = []

        for cell_to_update in cells_to_update:
            cell = self._cells[cell_to_update.row_index, cell_to_update.column_index]
            if paragraph_id := cell.paragraph_id:
                paragraph_update_data.append((paragraph_id, cell.content))

        return paragraph_update_data
