from typing import Any

from deps_document_layout.model.document_layout import Barcode

from ....point import SerializedPoint
from .base_line_element import SerializedBaseLineElement

__all__ = ["SerializedBarcode"]


class SerializedBarcode(SerializedBaseLineElement):
    value: str
    kind: str

    @classmethod
    def from_model(cls, barcode: Barcode) -> "SerializedBarcode":
        return cls(
            order=barcode.order,
            confidence=barcode.confidence,
            polygon=[SerializedPoint.from_model(point) for point in barcode.polygon],
            value=barcode.value,
            kind=barcode.kind,
        )

    def to_model(self) -> Barcode:
        return Barcode(
            order=self.order,
            confidence=self.confidence,
            polygon=tuple(p.to_model() for p in self.polygon),
            value=self.value,
            kind=self.kind,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "value": self.value,
            "kind": self.kind,
            "order": self.order,
            "confidence": self.confidence,
            "polygon": [point.to_dict() for point in self.polygon],
        }
