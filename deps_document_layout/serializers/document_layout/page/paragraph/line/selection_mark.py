from typing import Any

from deps_document_layout.model.document_layout import SelectionMark

from ....point import SerializedPoint
from .base_line_element import SerializedBaseLineElement

__all__ = ["SerializedSelectionMark"]


class SerializedSelectionMark(SerializedBaseLineElement):
    state: str

    @classmethod
    def from_model(cls, selection_mark: SelectionMark) -> "SerializedSelectionMark":
        return cls(
            order=selection_mark.order,
            confidence=selection_mark.confidence,
            polygon=[SerializedPoint.from_model(point) for point in selection_mark.polygon],
            state=selection_mark.state,
        )

    def to_model(self) -> SelectionMark:
        return SelectionMark(
            order=self.order,
            confidence=self.confidence,
            polygon=tuple(p.to_model() for p in self.polygon),
            state=self.state,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "state": self.state,
            "order": self.order,
            "confidence": self.confidence,
            "polygon": [point.to_dict() for point in self.polygon],
        }
