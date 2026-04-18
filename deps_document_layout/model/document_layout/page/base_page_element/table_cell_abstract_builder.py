from abc import ABC

from ....shared import Polygon
from .table_abstract_builder import AbstractTableBuilder

__all__ = ["AbstractCellBuilder"]


class AbstractCellBuilder(AbstractTableBuilder, ABC):
    def with_content(self, content: str) -> "AbstractCellBuilder":
        self._add_element_to_parent()

        return self._parent.with_content(content)

    def with_column_index(self, column_index: int) -> "AbstractCellBuilder":
        self._add_element_to_parent()

        return self._parent.with_column_index(column_index)

    def with_column_span(self, column_span: int) -> "AbstractCellBuilder":
        self._add_element_to_parent()

        return self._parent.with_column_span(column_span)

    def with_row_index(self, row_index: int) -> "AbstractCellBuilder":
        self._add_element_to_parent()

        return self._parent.with_row_index(row_index)

    def with_row_span(self, row_span: int) -> "AbstractCellBuilder":
        self._add_element_to_parent()

        return self._parent.with_row_span(row_span)

    def with_polygon(self, polygon: Polygon) -> "AbstractCellBuilder":
        self._add_element_to_parent()

        return self._parent.with_polygon(polygon)

    def with_kind(self, kind: str) -> "AbstractCellBuilder":
        self._add_element_to_parent()

        return self._parent.with_kind(kind)
