from typing import Any, Optional

from pydantic import Field

from deps_document_layout.model import EntityId
from deps_document_layout.model.document_layout import KeyValuePair, KeyValuePairElement

from ..configured_base_serializer import ConfiguredBaseSerializer
from ..point import SerializedPoint

__all__ = ["SerializedKeyValuePairElement", "SerializedKeyValuePair"]


class SerializedKeyValuePairElement(ConfiguredBaseSerializer):
    content: str
    polygon: list[SerializedPoint]
    paragraph_id: Optional[str] = Field(None, alias="paragraphId")

    @classmethod
    def from_model(cls, element: KeyValuePairElement) -> "SerializedKeyValuePairElement":
        return cls(
            content=element.content,
            polygon=[SerializedPoint.from_model(point) for point in element.polygon],
            paragraph_id=element.paragraph_id() if element.paragraph_id else None,
        )

    def to_model(self) -> KeyValuePairElement:
        return KeyValuePairElement(
            content=self.content,
            polygon=tuple(p.to_model() for p in self.polygon),
            paragraph_id=EntityId(self.paragraph_id) if self.paragraph_id is not None else None,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "content": self.content,
            "polygon": [point.to_dict() for point in self.polygon],
            "paragraph_id": self.paragraph_id,
        }


class SerializedKeyValuePair(ConfiguredBaseSerializer):
    id: str
    key: SerializedKeyValuePairElement
    value: Optional[SerializedKeyValuePairElement] = None
    confidence: float
    order: int

    @classmethod
    def from_model(cls, key_value_pair: KeyValuePair) -> "SerializedKeyValuePair":
        value = None if key_value_pair.value is None else SerializedKeyValuePairElement.from_model(key_value_pair.value)
        return cls(
            id=key_value_pair.id(),
            key=SerializedKeyValuePairElement.from_model(key_value_pair.key),
            confidence=key_value_pair.confidence,
            order=key_value_pair.order,
            value=value,
        )

    def to_model(self) -> KeyValuePair:
        return KeyValuePair(
            id_=EntityId(self.id),
            order=self.order,
            confidence=self.confidence,
            key=self.key.to_model(),
            value=self.value.to_model() if self.value is not None else None,
        )

    def to_dict(self, page_id: str, parsing_type: str) -> dict[str, Any]:
        return {
            "id": self.id,
            "order": self.order,
            "key": self.key.to_dict(),
            "value": self.value.to_dict() if self.value else None,
            "confidence": self.confidence,
            "page_id": page_id,
            "parsing_type": parsing_type,
        }
