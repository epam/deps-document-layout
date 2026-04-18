from abc import ABC

from .....shared import Polygon
from ..abstract_builder import AbstractBasePageElementBuilder
from ..key_value_pair_element_abstract_builder import AbstractKeyValuePairElementBuilder
from ..table_cell_abstract_builder import AbstractCellBuilder

__all__ = ["AbstractParagraphBuilder"]


class AbstractParagraphBuilder(  # noqa: WPS215
    AbstractKeyValuePairElementBuilder, AbstractCellBuilder, AbstractBasePageElementBuilder, ABC  # type: ignore
):
    def with_content(self, content: str) -> "AbstractParagraphBuilder":
        self._add_element_to_parent()

        return self._parent.with_content(content)

    def with_confidence(self, confidence: float) -> "AbstractParagraphBuilder":
        self._add_element_to_parent()

        return self._parent.with_confidence(confidence)

    def with_polygon(self, polygon: Polygon) -> "AbstractParagraphBuilder":
        self._add_element_to_parent()

        return self._parent.with_polygon(polygon)

    def with_role(self, role: str) -> "AbstractParagraphBuilder":
        self._add_element_to_parent()

        return self._parent.with_role(role)

    def with_line(self) -> "AbstractParagraphBuilder":
        self._add_element_to_parent()

        return self._parent.with_line()
