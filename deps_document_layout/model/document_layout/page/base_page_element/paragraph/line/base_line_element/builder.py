from abc import ABC
from typing import Any, Optional

from .......shared import Polygon
from .abstract_builder import AbstractBaseLineElementBuilder

__all__ = ["BaseLineElementBuilder"]


class BaseLineElementBuilder(AbstractBaseLineElementBuilder, ABC):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._order: Optional[int] = None
        self._confidence: Optional[float] = None
        self._polygon: Optional[Polygon] = None

    def with_order(self, order: int) -> "AbstractBaseLineElementBuilder":
        if self._order is None:
            self._order = order
        else:
            raise RuntimeError("Base line element order is already defined.")

        return self

    def with_confidence(self, confidence: float) -> "AbstractBaseLineElementBuilder":
        if self._confidence is None:
            self._confidence = confidence
        else:
            raise RuntimeError("Base line element confidence is already defined.")

        return self

    def with_polygon(self, polygon: Polygon) -> "AbstractBaseLineElementBuilder":
        if self._polygon is None:
            self._polygon = polygon
        else:
            raise RuntimeError("Base line element polygon is already defined.")

        return self

    def _add_to_parent(self) -> None:
        pass
