from typing import Any

from deps_document_layout.model.document_layout import Signature

from ....point import SerializedPoint
from .base_line_element import SerializedBaseLineElement

__all__ = ["SerializedSignature"]


class SerializedSignature(SerializedBaseLineElement):
    value: str

    @classmethod
    def from_model(cls, signature: Signature) -> "SerializedSignature":
        return cls(
            order=signature.order,
            confidence=signature.confidence,
            polygon=[SerializedPoint.from_model(point) for point in signature.polygon],
            value=signature.value,
        )

    def to_model(self) -> Signature:
        return Signature(
            order=self.order,
            confidence=self.confidence,
            polygon=tuple(p.to_model() for p in self.polygon),
            value=self.value,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "value": self.value,
            "order": self.order,
            "confidence": self.confidence,
            "polygon": [point.to_dict() for point in self.polygon],
        }
