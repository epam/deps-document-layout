from typing import Any, Optional

from ......shared import EntityId, Polygon
from ...paragraph import Paragraph, ParagraphBuilder
from ...table_cell_abstract_builder import AbstractCellBuilder
from .cell import Cell

__all__ = ["CellBuilder"]


class CellBuilder(AbstractCellBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._content: Optional[str] = None
        self._column_index: Optional[int] = None
        self._column_span: Optional[int] = None
        self._row_index: Optional[int] = None
        self._row_span: Optional[int] = None
        self._polygon: Optional[Polygon] = None
        self._kind: Optional[str] = None
        self._paragraph_id: Optional[EntityId] = None

    def with_content(self, content: str) -> "CellBuilder":
        if self._content is None:
            self._content = content
        else:
            raise RuntimeError("Cell content is already defined.")

        return self

    def with_paragraph_content(self) -> ParagraphBuilder:
        if self._content is not None:
            raise RuntimeError("Cell content is already defined.")

        if self._polygon is not None:
            raise RuntimeError("Cell polygon is already defined.")

        if self._paragraph_id is None:
            return self._ParagraphBuilder(parent=self).with_order(self._get_next_page_element_order())  # type: ignore

        raise RuntimeError("Cell element paragraph is already defined.")

    def with_column_index(self, column_index: int) -> "CellBuilder":
        if self._column_index is None:
            self._column_index = column_index
        else:
            raise RuntimeError("Cell column index is already defined.")

        return self

    def with_column_span(self, column_span: int) -> "CellBuilder":
        if self._column_span is None:
            self._column_span = column_span
        else:
            raise RuntimeError("Cell column span is already defined.")

        return self

    def with_row_index(self, row_index: int) -> "CellBuilder":
        if self._row_index is None:
            self._row_index = row_index
        else:
            raise RuntimeError("Cell row index is already defined.")

        return self

    def with_row_span(self, row_span: int) -> "CellBuilder":
        if self._row_span is None:
            self._row_span = row_span
        else:
            raise RuntimeError("Cell row span is already defined.")

        return self

    def with_polygon(self, polygon: Polygon) -> "CellBuilder":
        if self._polygon is None:
            self._polygon = polygon
        else:
            raise RuntimeError("Cell polygon is already defined.")

        return self

    def with_kind(self, kind: str) -> "CellBuilder":
        if self._kind is None:
            self._kind = kind
        else:
            raise RuntimeError("Cell kind is already defined.")

        return self

    def _add_paragraph(self, paragraph: Paragraph) -> None:
        self._check_parent()

        self._paragraph_id = paragraph.id
        self._content = paragraph.content
        self._polygon = paragraph.polygon

        self._parent._add_paragraph(paragraph)

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Cell:
        return Cell(
            content=self._content,
            column_index=self._column_index,
            column_span=self._column_span,
            row_index=self._row_index,
            row_span=self._row_span,
            polygon=self._polygon,
            kind=self._kind,
            paragraph_id=self._paragraph_id,
        )

    class _ParagraphBuilder(ParagraphBuilder):
        def _add_to_parent(self) -> None:
            self._parent._add_paragraph(self._build())
