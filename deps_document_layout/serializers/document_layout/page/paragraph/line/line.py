from typing import Any, Optional

from pydantic import Field

from deps_document_layout.model.document_layout import Line

from ....configured_base_serializer import ConfiguredBaseSerializer
from ....point import SerializedPoint
from .barcode import SerializedBarcode
from .formula import SerializedFormula
from .selection_mark import SerializedSelectionMark
from .signature import SerializedSignature
from .word import SerializedWord

__all__ = ["SerializedLine"]


class SerializedLine(ConfiguredBaseSerializer):
    order: int
    content: str
    confidence: Optional[float] = None
    polygon: list[SerializedPoint]
    words: list[SerializedWord]
    selection_marks: list[SerializedSelectionMark] = Field(..., alias="selectionMarks")
    barcodes: list[SerializedBarcode]
    formulas: list[SerializedFormula]
    signatures: list[SerializedSignature]

    @classmethod
    def from_model(cls, line: Line) -> "SerializedLine":
        return cls(
            order=line.order,
            content=line.content,
            polygon=[SerializedPoint.from_model(point) for point in line.polygon],
            confidence=line.confidence,
            words=[SerializedWord.from_model(word) for word in line.words],
            selection_marks=[SerializedSelectionMark.from_model(mark) for mark in line.selection_marks],
            barcodes=[SerializedBarcode.from_model(code) for code in line.barcodes],
            formulas=[SerializedFormula.from_model(formula) for formula in line.formulas],
            signatures=[SerializedSignature.from_model(signature) for signature in line.signatures],
        )

    def to_model(self) -> Line:
        return Line(
            order=self.order,
            content=self.content,
            polygon=tuple(p.to_model() for p in self.polygon),
            confidence=self.confidence,
            words=tuple(w.to_model() for w in self.words),
            selection_marks=tuple(mark.to_model() for mark in self.selection_marks),
            barcodes=tuple(barcode.to_model() for barcode in self.barcodes),
            formulas=tuple(formula.to_model() for formula in self.formulas),
            signatures=tuple(signature.to_model() for signature in self.signatures),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "order": self.order,
            "content": self.content,
            "confidence": self.confidence,
            "words": [word.to_dict() for word in self.words],
            "selection_marks": [selection_mark.to_dict() for selection_mark in self.selection_marks],
            "barcodes": [barcode.to_dict() for barcode in self.barcodes],
            "formulas": [formula.to_dict() for formula in self.formulas],
            "signatures": [signature.to_dict() for signature in self.signatures],
            "polygon": [point.to_dict() for point in self.polygon],
        }
