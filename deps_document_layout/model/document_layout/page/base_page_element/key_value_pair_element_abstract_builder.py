from abc import ABC

from ....shared import Polygon
from .key_value_pair_abstract_builder import AbstractKeyValuePairBuilder

__all__ = ["AbstractKeyValuePairElementBuilder"]


class AbstractKeyValuePairElementBuilder(AbstractKeyValuePairBuilder, ABC):
    def with_content(self, content: str) -> "AbstractKeyValuePairBuilder":
        self._add_element_to_parent()

        return self._parent.with_content(content)

    def with_polygon(self, polygon: Polygon) -> "AbstractKeyValuePairBuilder":
        self._add_element_to_parent()

        return self._parent.with_polygon(polygon)
