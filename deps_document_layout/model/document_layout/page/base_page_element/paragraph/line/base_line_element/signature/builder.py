from typing import Any, Optional

from ..builder import BaseLineElementBuilder
from .abstract_builder import AbstractSignatureBuilder
from .signature import Signature

__all__ = ["SignatureBuilder"]


class SignatureBuilder(BaseLineElementBuilder, AbstractSignatureBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._value: Optional[str] = None

    def with_value(self, value: str) -> "SignatureBuilder":
        if self._value is None:
            self._value = value
        else:
            raise RuntimeError("Signature value is already defined.")

        return self

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Signature:
        return Signature(
            order=self._order,
            value=self._value,
            confidence=self._confidence,
            polygon=self._polygon,
        )
