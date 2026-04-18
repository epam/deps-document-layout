from typing import Any, Optional

from ..builder import BaseLineElementBuilder
from .abstract_builder import AbstractBarcodeBuilder
from .barcode import Barcode

__all__ = ["BarcodeBuilder"]


class BarcodeBuilder(BaseLineElementBuilder, AbstractBarcodeBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._value: Optional[str] = None
        self._kind: Optional[str] = None

    def with_value(self, value: str) -> "BarcodeBuilder":
        if self._value is None:
            self._value = value
        else:
            raise RuntimeError("Barcode value is already defined.")

        return self

    def with_kind(self, kind: str) -> "BarcodeBuilder":
        if self._kind is None:
            self._kind = kind
        else:
            raise RuntimeError("Barcode kind is already defined.")

        return self

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Barcode:
        return Barcode(
            order=self._order,
            value=self._value,
            kind=self._kind,
            confidence=self._confidence,
            polygon=self._polygon,
        )
