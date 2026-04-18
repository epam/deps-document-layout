from abc import ABC

from .......shared import Polygon
from ..abstract_builder import AbstractLineBuilder

__all__ = ["AbstractBaseLineElementBuilder"]


class AbstractBaseLineElementBuilder(AbstractLineBuilder, ABC):
    def with_order(self, order: int) -> "AbstractBaseLineElementBuilder":
        self._add_element_to_parent()

        return self._parent.with_order(order)

    def with_confidence(self, confidence: float) -> "AbstractBaseLineElementBuilder":
        self._add_element_to_parent()

        return self._parent.with_confidence(confidence)

    def with_polygon(self, polygon: Polygon) -> "AbstractBaseLineElementBuilder":
        self._add_element_to_parent()

        return self._parent.with_polygon(polygon)
