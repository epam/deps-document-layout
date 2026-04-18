from typing import Any, Optional

from ......shared import EntityId, Polygon
from ...key_value_pair_element_abstract_builder import (
    AbstractKeyValuePairElementBuilder,
)
from ...paragraph import Paragraph, ParagraphBuilder
from .element import KeyValuePairElement

__all__ = ["KeyValuePairElementBuilder"]


class KeyValuePairElementBuilder(AbstractKeyValuePairElementBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._content: Optional[str] = None
        self._polygon: Optional[Polygon] = None
        self._paragraph_id: Optional[EntityId] = None

    def with_content(self, content: str) -> "KeyValuePairElementBuilder":
        if self._content is None:
            self._content = content
        else:
            raise RuntimeError("Key-value pair element content is already defined.")

        return self

    def with_paragraph_content(self) -> ParagraphBuilder:
        if self._content is not None:
            raise RuntimeError("Key-value pair element content is already defined.")

        if self._polygon is not None:
            raise RuntimeError("Key-value pair element polygon is already defined.")

        if self._paragraph_id is None:
            return self._ParagraphBuilder(parent=self).with_order(self._get_next_page_element_order())  # type: ignore

        raise RuntimeError("Key-value pair element paragraph is already defined.")

    def with_polygon(self, polygon: Polygon) -> "KeyValuePairElementBuilder":
        if self._polygon is None:
            self._polygon = polygon
        else:
            raise RuntimeError("Key-value pair element polygon is already defined.")

        return self

    def _add_paragraph(self, paragraph: Paragraph) -> None:
        self._check_parent()

        self._paragraph_id = paragraph.id
        self._content = paragraph.content
        self._polygon = paragraph.polygon

        self._parent._add_paragraph(paragraph)

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> KeyValuePairElement:
        return KeyValuePairElement(
            content=self._content,
            polygon=self._polygon,
            paragraph_id=self._paragraph_id,
        )

    class _ParagraphBuilder(ParagraphBuilder):
        def _add_to_parent(self) -> None:
            self._parent._add_paragraph(self._build())
