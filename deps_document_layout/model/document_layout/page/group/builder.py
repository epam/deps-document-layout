from typing import TYPE_CHECKING, Any, Optional

from ....shared import EntityId
from ..abstract_builder import AbstractPageBuilder
from ..abstract_group_builder import AbstractGroupBuilder
from ..base_page_element import (
    ImageBuilder,
    KeyValuePairBuilder,
    ParagraphBuilder,
    TableBuilder,
)
from .group import Group

if TYPE_CHECKING:
    from ..base_page_element import Image, KeyValuePair, Paragraph, Table

__all__ = ["GroupBuilder"]


class GroupBuilder(AbstractGroupBuilder):
    def __init__(self, *, name: str, parent: AbstractPageBuilder):
        super().__init__(parent=parent)

        self._id: Optional[EntityId] = None
        self._name: Optional[str] = name
        self._members: set[EntityId] = set()

        self._new_member_is_expected: bool = False

    def with_element(self) -> "GroupBuilder":
        self._new_member_is_expected = True
        return self

    def with_image(self) -> ImageBuilder:
        if self._new_member_is_expected:
            self._new_member_is_expected = False
            return self._ImageBuilder(parent=self).with_order(self._get_next_page_element_order())
        self._add_to_parent()
        return self._parent.with_image()

    def with_paragraph(self) -> ParagraphBuilder:
        if self._new_member_is_expected:
            self._new_member_is_expected = False
            return self._ParagraphBuilder(parent=self).with_order(self._get_next_page_element_order())
        self._add_to_parent()
        return self._parent.with_paragraph()

    def with_table(self) -> TableBuilder:
        if self._new_member_is_expected:
            self._new_member_is_expected = False
            return self._TableBuilder(parent=self).with_order(self._get_next_page_element_order())
        self._add_to_parent()
        return self._parent.with_table()

    def with_key_value_pair(self) -> KeyValuePairBuilder:
        if self._new_member_is_expected:
            self._new_member_is_expected = False
            return self._KeyValuePairBuilder(parent=self).with_order(self._get_next_page_element_order())
        self._add_to_parent()
        return self._parent.with_key_value_pair()

    def _add_paragraph(self, paragraph: "Paragraph") -> None:
        self._members.add(paragraph.id)
        super()._add_paragraph(paragraph)

    def _add_image(self, image: "Image") -> None:
        self._members.add(image.id)
        super()._add_image(image)

    def _add_table(self, table: "Table") -> None:
        self._members.add(table.id)
        super()._add_table(table)

    def _add_key_value_pair(self, key_value_pair: "KeyValuePair") -> None:
        self._members.add(key_value_pair.id)
        super()._add_key_value_pair(key_value_pair)

    def _build(self) -> Any:
        return Group(
            id_=self._id or EntityId(),
            name=self._name,
            members=frozenset(self._members),
        )

    class _ImageBuilder(ImageBuilder):
        def _add_to_parent(self) -> None:
            self._add_image(self._build())

    class _TableBuilder(TableBuilder):
        def _add_to_parent(self) -> None:
            self._add_table(self._build())

    class _KeyValuePairBuilder(KeyValuePairBuilder):
        def _add_to_parent(self) -> None:
            self._add_key_value_pair(self._build())

    class _ParagraphBuilder(ParagraphBuilder):
        def _add_to_parent(self) -> None:
            self._add_paragraph(self._build())
