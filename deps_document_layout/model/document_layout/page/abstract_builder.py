from abc import ABC
from typing import TYPE_CHECKING

from ..abstract_builder import AbstractDocumentLayoutBuilder
from ..parsing_type import ParsingType

if TYPE_CHECKING:
    from .base_page_element import Image, KeyValuePair, Paragraph, Table

__all__ = ["AbstractPageBuilder"]


class AbstractPageBuilder(AbstractDocumentLayoutBuilder, ABC):
    def with_id(self, id_: str) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_id(id_)

    def with_page_number(self, page_number: int) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_page_number(page_number)

    def with_parsing_type(self, parsing_type: ParsingType) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_parsing_type(parsing_type)

    def with_dimension(self, width: int, height: int, unit: str) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_dimension(width=width, height=height, unit=unit)

    def with_language(self, language_code: str, confidence: float) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_language(language_code=language_code, confidence=confidence)

    def with_file_path(self, file_path: str) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_file_path(file_path=file_path)

    def with_transformations(self) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_transformations()

    def with_image(self) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_image()

    def with_paragraph(self) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_paragraph()

    def with_table(self) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_table()

    def with_key_value_pair(self) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_key_value_pair()

    def with_group(self, name: str) -> "AbstractPageBuilder":
        self._add_element_to_parent()

        return self._parent.with_group(name)

    def _add_paragraph(self, paragraph: "Paragraph") -> None:
        self._check_parent()
        self._parent._add_paragraph(paragraph)

    def _add_image(self, image: "Image") -> None:
        self._check_parent()
        self._parent._add_image(image)

    def _add_table(self, table: "Table") -> None:
        self._check_parent()
        self._parent._add_table(table)

    def _add_key_value_pair(self, key_value_pair: "KeyValuePair") -> None:
        self._check_parent()
        self._parent._add_key_value_pair(key_value_pair)

    def _get_next_page_element_order(self) -> int:
        self._check_parent()

        return self._parent._get_next_page_element_order()
