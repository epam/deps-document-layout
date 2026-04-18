from abc import ABC

from ......shared import Polygon
from ..abstract_builder import AbstractParagraphBuilder

__all__ = ["AbstractLineBuilder"]


class AbstractLineBuilder(AbstractParagraphBuilder, ABC):
    def with_order(self, order: int) -> "AbstractLineBuilder":
        self._add_element_to_parent()

        return self._parent.with_order(order)

    def with_content(self, content: str) -> "AbstractLineBuilder":
        self._add_element_to_parent()

        return self._parent.with_content(content)

    def with_confidence(self, confidence: float) -> "AbstractLineBuilder":
        self._add_element_to_parent()

        return self._parent.with_confidence(confidence)

    def with_polygon(self, polygon: Polygon) -> "AbstractLineBuilder":
        self._add_element_to_parent()

        return self._parent.with_polygon(polygon)

    def with_word(self) -> "AbstractLineBuilder":
        self._add_element_to_parent()

        return self._parent.with_word()

    def with_selection_mark(self) -> "AbstractLineBuilder":
        self._add_element_to_parent()

        return self._parent.with_selection_mark()

    def with_barcode(self) -> "AbstractLineBuilder":
        self._add_element_to_parent()

        return self._parent.with_barcode()

    def with_formula(self) -> "AbstractLineBuilder":
        self._add_element_to_parent()

        return self._parent.with_formula()

    def with_signature(self) -> "AbstractLineBuilder":
        self._add_element_to_parent()

        return self._parent.with_signature()
