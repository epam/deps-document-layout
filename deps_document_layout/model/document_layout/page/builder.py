from typing import Any, Optional

from ...shared import EntityId
from ..parsing_type import ParsingType
from .abstract_builder import AbstractPageBuilder
from .base_page_element import (
    Image,
    ImageBuilder,
    KeyValuePair,
    KeyValuePairBuilder,
    Paragraph,
    ParagraphBuilder,
    Table,
    TableBuilder,
)
from .dimension import Dimension
from .group import Group, GroupBuilder
from .language import Language
from .page import Page
from .transformations import Transformations, TransformationsBuilder

__all__ = ["PageBuilder"]


class PageBuilder(AbstractPageBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._id: Optional[EntityId] = None
        self._page_number: Optional[int] = None
        self._parsing_type: Optional[ParsingType] = None
        self._dimension: Optional[Dimension] = None
        self._languages: list[Language] = []
        self._file_path: Optional[str] = None
        self._transformations: Optional[Transformations] = None
        self._groups: list[Group] = []
        self._images: list[Image] = []
        self._tables: list[Table] = []
        self._key_value_pairs: list[KeyValuePair] = []
        self._paragraphs: list[Paragraph] = []

        self._page_element_order: int = -1

    def with_id(self, id_: str) -> "PageBuilder":
        if self._id is None:
            self._id = EntityId(id_)
        else:
            raise RuntimeError("Page id is already defined.")

        return self

    def with_page_number(self, page_number: int) -> "PageBuilder":
        if self._page_number is None:
            self._page_number = page_number
        else:
            raise RuntimeError("Page number is already defined.")

        return self

    def with_parsing_type(self, parsing_type: ParsingType) -> "PageBuilder":
        if self._parsing_type is None:
            self._parsing_type = parsing_type
        else:
            raise RuntimeError("Page parsing type is already defined.")

        return self

    def with_dimension(self, width: int, height: int, unit: str) -> "PageBuilder":
        if self._dimension is None:
            self._dimension = Dimension(width=width, height=height, unit=unit)
        else:
            raise RuntimeError("Page dimension is already defined.")

        return self

    def with_language(self, language_code: str, confidence: float) -> "PageBuilder":
        language = Language(language_code=language_code, confidence=confidence)

        if language in self._languages:
            raise RuntimeError(f"Page language {language} is already added.")
        else:
            self._languages.append(language)

        return self

    def with_file_path(self, file_path: str) -> "PageBuilder":
        if self._file_path is None:
            self._file_path = file_path
        else:
            raise RuntimeError("Page file path is already defined.")

        return self

    def with_transformations(self) -> TransformationsBuilder:
        if self._transformations is None:
            return self._TransformationsBuilder(parent=self)

        raise RuntimeError("Page transformations are already defined.")

    def with_image(self) -> ImageBuilder:
        return self._ImageBuilder(parent=self).with_order(self._get_next_page_element_order())

    def with_paragraph(self) -> ParagraphBuilder:
        return self._ParagraphBuilder(parent=self).with_order(self._get_next_page_element_order())

    def with_table(self) -> TableBuilder:
        return self._TableBuilder(parent=self).with_order(self._get_next_page_element_order())

    def with_key_value_pair(self) -> KeyValuePairBuilder:
        return self._KeyValuePairBuilder(parent=self).with_order(self._get_next_page_element_order())

    def with_group(self, name: str) -> GroupBuilder:
        return self._GroupBuilder(parent=self, name=name)

    def _add_to_parent(self) -> None:
        pass

    def _add_paragraph(self, paragraph: Paragraph) -> None:
        self._paragraphs.append(paragraph)

    def _add_image(self, image: Image) -> None:
        self._images.append(image)

    def _add_table(self, table: Table) -> None:
        self._tables.append(table)

    def _add_key_value_pair(self, key_value_pair: KeyValuePair) -> None:
        self._key_value_pairs.append(key_value_pair)

    def _build(self) -> Page:
        return Page(
            id_=EntityId() if self._id is None else self._id,
            page_number=self._page_number,
            parsing_type=self._parsing_type,
            dimension=self._dimension,
            languages=tuple(self._languages),
            file_path=self._file_path,
            transformations=self._transformations,
            images=tuple(self._images),
            tables=tuple(self._tables),
            key_value_pairs=tuple(self._key_value_pairs),
            paragraphs=tuple(self._paragraphs),
            groups=tuple(self._groups),
        )

    class _TransformationsBuilder(TransformationsBuilder):
        def _add_to_parent(self) -> None:
            self._parent._transformations = self._build()

    class _ImageBuilder(ImageBuilder):
        def _add_to_parent(self) -> None:
            self._parent._images.append(self._build())

    class _TableBuilder(TableBuilder):
        def _add_to_parent(self) -> None:
            self._parent._tables.append(self._build())

    class _KeyValuePairBuilder(KeyValuePairBuilder):
        def _add_to_parent(self) -> None:
            self._parent._key_value_pairs.append(self._build())

    class _ParagraphBuilder(ParagraphBuilder):
        def _add_to_parent(self) -> None:
            self._parent._paragraphs.append(self._build())

    class _GroupBuilder(GroupBuilder):
        def _add_to_parent(self) -> None:
            self._parent._groups.append(self._build())

    def _get_next_page_element_order(self) -> int:
        self._page_element_order += 1

        return self._page_element_order
