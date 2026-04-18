from typing import Any, Optional

from .....shared import EntityId
from ..builder import BasePageElementBuilder
from ..key_value_pair_abstract_builder import AbstractKeyValuePairBuilder
from .element import KeyValuePairElement, KeyValuePairElementBuilder
from .key_value_pair import KeyValuePair

__all__ = ["KeyValuePairBuilder"]


class KeyValuePairBuilder(BasePageElementBuilder, AbstractKeyValuePairBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._confidence: Optional[float] = None
        self._key: Optional[KeyValuePairElement] = None
        self._value: Optional[KeyValuePairElement] = None

    def with_confidence(self, confidence: float) -> "KeyValuePairBuilder":
        if self._confidence is None:
            self._confidence = confidence
        else:
            raise RuntimeError("Key-value pair confidence is already defined.")

        return self

    def with_key(self) -> "KeyValuePairBuilder._KeyBuilder":
        if self._key is None:
            return self._KeyBuilder(parent=self)

        raise RuntimeError("Key-value pair key is already defined.")

    def with_value(self) -> "KeyValuePairBuilder._ValueBuilder":
        if self._value is None:
            return self._ValueBuilder(parent=self)

        raise RuntimeError("Key-value pair value is already defined.")

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> KeyValuePair:
        return KeyValuePair(
            id_=EntityId() if self._id is None else self._id,
            order=self._order,
            confidence=self._confidence,
            key=self._key,
            value=self._value,
        )

    class _KeyBuilder(KeyValuePairElementBuilder):
        def _add_to_parent(self) -> None:
            self._parent._key = self._build()

    class _ValueBuilder(KeyValuePairElementBuilder):
        def _add_to_parent(self) -> None:
            self._parent._value = self._build()
