from typing import Any, Optional

from ..builder import BaseLineElementBuilder
from .abstract_builder import AbstractFormulaBuilder
from .formula import Formula

__all__ = ["FormulaBuilder"]


class FormulaBuilder(BaseLineElementBuilder, AbstractFormulaBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._value: Optional[str] = None
        self._kind: Optional[str] = None

    def with_value(self, value: str) -> "FormulaBuilder":
        if self._value is None:
            self._value = value
        else:
            raise RuntimeError("Formula value is already defined.")

        return self

    def with_kind(self, kind: str) -> "FormulaBuilder":
        if self._kind is None:
            self._kind = kind
        else:
            raise RuntimeError("Formula kind is already defined.")

        return self

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Formula:
        return Formula(
            order=self._order,
            value=self._value,
            kind=self._kind,
            confidence=self._confidence,
            polygon=self._polygon,
        )
