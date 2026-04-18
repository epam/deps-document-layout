from abc import ABC

from ..abstract_group_builder import AbstractGroupBuilder

__all__ = ["AbstractBasePageElementBuilder"]


class AbstractBasePageElementBuilder(AbstractGroupBuilder, ABC):
    def with_page_id(self, page_id: str) -> "AbstractBasePageElementBuilder":
        self._add_element_to_parent()

        return self._parent.with_page_id(page_id)

    def with_order(self, order: int) -> "AbstractBasePageElementBuilder":
        self._add_element_to_parent()

        return self._parent.with_order(order)
