from typing import Any, Optional

from .....shared import EntityId, Polygon
from ..builder import BasePageElementBuilder
from .abstract_builder import AbstractParagraphBuilder
from .line import Line, LineBuilder
from .paragraph import Paragraph

__all__ = ["ParagraphBuilder"]


class ParagraphBuilder(BasePageElementBuilder, AbstractParagraphBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._content: Optional[str] = None
        self._confidence: Optional[float] = None
        self._role: Optional[str] = None
        self._polygon: Optional[Polygon] = None
        self._lines: list[Line] = []

        self._line_order: int = -1

    def with_content(self, content: str) -> "ParagraphBuilder":
        if self._content is None:
            self._content = content
        else:
            raise RuntimeError("Paragraph content is already defined.")

        return self

    def with_confidence(self, confidence: float) -> "ParagraphBuilder":
        if self._confidence is None:
            self._confidence = confidence
        else:
            raise RuntimeError("Paragraph confidence is already defined.")

        return self

    def with_polygon(self, polygon: Polygon) -> "ParagraphBuilder":
        if self._polygon is None:
            self._polygon = polygon
        else:
            raise RuntimeError("Paragraph polygon is already defined.")

        return self

    def with_role(self, role: str) -> "ParagraphBuilder":
        if self._role is None:
            self._role = role
        else:
            raise RuntimeError("Paragraph role is already defined.")

        return self

    def with_line(self) -> LineBuilder:
        return self._LineBuilder(parent=self).with_order(self._get_next_line_order())

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Paragraph:
        return Paragraph(
            id_=EntityId() if self._id is None else self._id,
            order=self._order,
            confidence=self._confidence,
            polygon=self._polygon,
            content=self._content,
            role=self._role,
            lines=tuple(self._lines),
        )

    class _LineBuilder(LineBuilder):
        def _add_to_parent(self) -> None:
            self._parent._lines.append(self._build())

    def _get_next_line_order(self) -> int:
        self._line_order += 1

        return self._line_order
