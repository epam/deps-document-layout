from abc import ABC
from typing import Any, Optional

from ....shared import EntityId
from .abstract_builder import AbstractBasePageElementBuilder

__all__ = ["BasePageElementBuilder"]


class BasePageElementBuilder(AbstractBasePageElementBuilder, ABC):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._id: Optional[EntityId] = None
        self._order: Optional[int] = None

    def with_id(self, id_: str) -> "BasePageElementBuilder":
        if self._id is None:
            self._id = EntityId(id_)
        else:
            raise RuntimeError("Base page element id is already defined.")

        return self

    def with_order(self, order: int) -> "BasePageElementBuilder":
        if self._order is None:
            self._order = order
        else:
            raise RuntimeError("Base page element order is already defined.")

        return self

    def _add_to_parent(self) -> None:
        pass
