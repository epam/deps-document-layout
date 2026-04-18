from abc import ABC

from ..abstract_builder import AbstractBaseLineElementBuilder

__all__ = ["AbstractSignatureBuilder"]


class AbstractSignatureBuilder(AbstractBaseLineElementBuilder, ABC):
    def with_value(self, value: str) -> "AbstractSignatureBuilder":
        self._add_element_to_parent()

        return self._parent.with_value(value)
