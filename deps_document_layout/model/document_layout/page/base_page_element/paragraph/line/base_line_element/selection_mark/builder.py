from typing import Any, Optional

from ..builder import BaseLineElementBuilder
from .abstract_builder import AbstractSelectionMarkBuilder
from .selection_mark import SelectionMark

__all__ = ["SelectionMarkBuilder"]


class SelectionMarkBuilder(BaseLineElementBuilder, AbstractSelectionMarkBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._state: Optional[str] = None

    def with_state(self, state: str) -> "SelectionMarkBuilder":
        if self._state is None:
            self._state = state
        else:
            raise RuntimeError("Selection mark state is already defined.")

        return self

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> SelectionMark:
        return SelectionMark(
            order=self._order,
            state=self._state,
            confidence=self._confidence,
            polygon=self._polygon,
        )
