from typing import Optional

from ......shared import EntityId, Guard, ImmutableCheck, Polygon, RangeCheck
from .cell_update_data import CellUpdateData

__all__ = ["Cell"]


class Cell:
    content = Guard[str](str, ImmutableCheck())
    column_index = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))
    column_span = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=1))
    row_index = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))
    row_span = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=1))
    polygon = Guard[Polygon](tuple, ImmutableCheck())
    kind = Guard[str](str, ImmutableCheck())
    paragraph_id = Guard[EntityId](EntityId, ImmutableCheck())

    def __init__(
        self,
        content: str,
        column_index: int,
        column_span: int,
        row_index: int,
        row_span: int,
        polygon: Polygon,
        kind: Optional[str] = None,
        paragraph_id: Optional[EntityId] = None,
    ) -> None:
        self.content = content
        self.column_index = column_index
        self.column_span = column_span
        self.row_index = row_index
        self.row_span = row_span
        self.polygon = polygon

        if kind is not None:
            self.kind = kind

        if paragraph_id is not None:
            self.paragraph_id = paragraph_id

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.content == other.content
            and self.column_index == other.column_index
            and self.column_span == other.column_span
            and self.row_index == other.row_index
            and self.row_span == other.row_span
            and self.polygon == other.polygon
            and self.kind == other.kind
            and self.paragraph_id == other.paragraph_id
        )

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.content = }, "
            f"{self.column_index = }, "
            f"{self.column_span = }, "
            f"{self.row_index = }, "
            f"{self.row_span = }, "
            f"{self.polygon = }, "
            f"{self.kind = }, "
            f"{self.paragraph_id = }"
        )

    def clone(self, paragraph_map: dict[EntityId, EntityId]) -> "Cell":
        return self.__class__(
            content=self.content,
            column_index=self.column_index,
            column_span=self.column_span,
            row_index=self.row_index,
            row_span=self.row_span,
            polygon=self.polygon,
            kind=self.kind,
            paragraph_id=paragraph_map.get(self.paragraph_id),
        )

    def create_updated(self, cell_to_update: CellUpdateData) -> "Cell":
        return self.__class__(
            content=cell_to_update.content,
            column_index=self.column_index,
            column_span=self.column_span,
            row_index=self.row_index,
            row_span=self.row_span,
            polygon=self.polygon,
            kind=self.kind,
            paragraph_id=self.paragraph_id,
        )
