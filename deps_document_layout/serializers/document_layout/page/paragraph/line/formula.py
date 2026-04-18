from typing import Any

from deps_document_layout.model.document_layout import Formula

from ....point import SerializedPoint
from .base_line_element import SerializedBaseLineElement

__all__ = ["SerializedFormula"]


class SerializedFormula(SerializedBaseLineElement):
    value: str
    kind: str

    @classmethod
    def from_model(cls, formula: Formula) -> "SerializedFormula":
        return cls(
            order=formula.order,
            confidence=formula.confidence,
            polygon=[SerializedPoint.from_model(point) for point in formula.polygon],
            value=formula.value,
            kind=formula.kind,
        )

    def to_model(self) -> Formula:
        return Formula(
            order=self.order,
            confidence=self.confidence,
            polygon=tuple(p.to_model() for p in self.polygon),
            value=self.value,
            kind=self.kind,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "order": self.order,
            "confidence": self.confidence,
            "value": self.value,
            "kind": self.kind,
            "polygon": [point.to_dict() for point in self.polygon],
        }
