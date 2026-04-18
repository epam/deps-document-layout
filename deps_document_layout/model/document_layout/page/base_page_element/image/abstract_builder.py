from abc import ABC

from .....shared import Polygon
from ..abstract_builder import AbstractBasePageElementBuilder

__all__ = ["AbstractImageBuilder"]


class AbstractImageBuilder(AbstractBasePageElementBuilder, ABC):
    def with_title(self, title: str) -> "AbstractImageBuilder":
        self._add_element_to_parent()

        return self._parent.with_title(title)

    def with_file_path(self, file_path: str) -> "AbstractImageBuilder":
        self._add_element_to_parent()

        return self._parent.with_file_path(file_path)

    def with_polygon(self, polygon: Polygon) -> "AbstractImageBuilder":
        self._add_element_to_parent()

        return self._parent.with_polygon(polygon)
