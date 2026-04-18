from typing import Any, Optional

from deps_document_layout.model import EntityId
from deps_document_layout.model.document_layout import Paragraph

from ...configured_base_serializer import ConfiguredBaseSerializer
from ...point import SerializedPoint
from .line import SerializedLine

__all__ = ["SerializedParagraph"]


class SerializedParagraph(ConfiguredBaseSerializer):
    id: str
    order: int
    content: str
    confidence: Optional[float] = None
    role: Optional[str] = None
    polygon: list[SerializedPoint]
    lines: list[SerializedLine]

    @classmethod
    def from_model(cls, paragraph: Paragraph) -> "SerializedParagraph":
        return cls(
            id=paragraph.id(),
            order=paragraph.order,
            content=paragraph.content,
            polygon=[SerializedPoint.from_model(point) for point in paragraph.polygon],
            confidence=paragraph.confidence,
            role=paragraph.role,
            lines=[SerializedLine.from_model(line) for line in paragraph.lines],
        )

    def to_model(self) -> Paragraph:
        return Paragraph(
            id_=EntityId(self.id),
            order=self.order,
            content=self.content,
            confidence=self.confidence,
            role=self.role,
            polygon=tuple(p.to_model() for p in self.polygon),
            lines=tuple(line.to_model() for line in self.lines),
        )

    def to_dict(self, page_id: str, parsing_type: str) -> dict[str, Any]:
        return {
            "id": self.id,
            "order": self.order,
            "content": self.content,
            "confidence": self.confidence,
            "role": self.role,
            "polygon": [point.to_dict() for point in self.polygon],
            "lines": [line.to_dict() for line in self.lines],
            "page_id": page_id,
            "parsing_type": parsing_type,
        }
