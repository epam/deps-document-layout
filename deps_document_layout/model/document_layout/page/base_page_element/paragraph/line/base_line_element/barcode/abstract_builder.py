from abc import ABC

from ..abstract_builder import AbstractBaseLineElementBuilder

__all__ = ["AbstractBarcodeBuilder"]


class AbstractBarcodeBuilder(AbstractBaseLineElementBuilder, ABC):
    def with_value(self, value: str) -> "AbstractBarcodeBuilder":
        self._add_element_to_parent()

        return self._parent.with_value(value)

    def with_kind(self, kind: str) -> "AbstractBarcodeBuilder":
        self._add_element_to_parent()

        return self._parent.with_kind(kind)
