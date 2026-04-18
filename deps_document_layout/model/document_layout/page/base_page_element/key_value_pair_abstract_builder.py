from abc import ABC

from .abstract_builder import AbstractBasePageElementBuilder

__all__ = ["AbstractKeyValuePairBuilder"]


class AbstractKeyValuePairBuilder(AbstractBasePageElementBuilder, ABC):
    def with_confidence(self, confidence: float) -> "AbstractKeyValuePairBuilder":
        self._add_element_to_parent()

        return self._parent.with_confidence(confidence)

    def with_key(self) -> "AbstractKeyValuePairBuilder":
        self._add_element_to_parent()

        return self._parent.with_key()

    def with_value(self) -> "AbstractKeyValuePairBuilder":
        self._add_element_to_parent()

        return self._parent.with_value()
