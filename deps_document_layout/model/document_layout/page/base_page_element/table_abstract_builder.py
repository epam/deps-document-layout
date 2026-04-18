from abc import ABC

from ....shared import Polygon
from .abstract_builder import AbstractBasePageElementBuilder

__all__ = ["AbstractTableBuilder"]


class AbstractTableBuilder(AbstractBasePageElementBuilder, ABC):
    def with_confidence(self, confidence: float) -> "AbstractTableBuilder":
        self._add_element_to_parent()

        return self._parent.with_confidence(confidence)

    def with_polygon(self, polygon: Polygon) -> "AbstractTableBuilder":
        self._add_element_to_parent()

        return self._parent.with_polygon(polygon)

    def with_column_count(self, column_count: int) -> "AbstractTableBuilder":
        self._add_element_to_parent()

        return self._parent.with_column_count(column_count)

    def with_row_count(self, row_count: int) -> "AbstractTableBuilder":
        self._add_element_to_parent()

        return self._parent.with_row_count(row_count)

    def with_cell(self) -> "AbstractTableBuilder":
        self._add_element_to_parent()

        return self._parent.with_cell()
