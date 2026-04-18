from abc import ABC

from ..abstract_builder import AbstractBaseLineElementBuilder

__all__ = ["AbstractSelectionMarkBuilder"]


class AbstractSelectionMarkBuilder(AbstractBaseLineElementBuilder, ABC):
    def with_state(self, state: str) -> "AbstractSelectionMarkBuilder":
        self._add_element_to_parent()

        return self._parent.with_state(state)
