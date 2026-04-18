from typing import Iterator, Optional

from deps_document_layout.constants import DEFAULT_CONFIDENCE

from .....shared import EntityId, Guard, ImmutableCheck, Polygon, RangeCheck
from ..base_page_element import BasePageElement
from .line import Line, LineUpdateData, Style, Word

__all__ = ["Paragraph"]

FIRST_ELEMENT: int = 0


class Paragraph(BasePageElement):
    content = Guard[str](str)
    confidence = Guard[float](float, RangeCheck(min_value=0, max_value=1))
    role = Guard[str](str, ImmutableCheck())
    polygon = Guard[Polygon](tuple, ImmutableCheck())

    def __init__(
        self,
        id_: EntityId,
        order: int,
        content: str,
        polygon: Polygon,
        lines: tuple[Line, ...],
        confidence: Optional[float] = None,
        role: Optional[str] = None,
    ) -> None:
        super().__init__(id_=id_, order=order)
        self.content = content
        self.polygon = polygon

        if confidence is not None:
            self.confidence = confidence
        if role is not None:
            self.role = role

        self._lines: dict[int, Line] = {line.order: line for line in lines}

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.id == other.id

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.id = }, "
            f"{self.order = }, "
            f"{self.content = }, "
            f"{self.polygon = }, "
            f"{self.confidence = }, "
            f"{self.role = }, "
            f"{self.lines = }"
        )

    def __iter__(self) -> Iterator[Line]:
        return iter(self.lines)

    @property
    def lines(self) -> tuple[Line, ...]:
        return tuple(sorted(self._lines.values(), key=lambda line: line.order))

    def get_elements(self) -> tuple[Line, ...]:
        return self.lines

    def clone(self) -> "Paragraph":
        return self.__class__(
            id_=EntityId(),
            order=self.order,
            content=self.content,
            polygon=self.polygon,
            lines=tuple(line.clone() for line in self.lines),
            confidence=self.confidence,
            role=self.role,
        )

    def update_lines(self, lines_to_update: list[LineUpdateData]) -> None:
        for line_to_update in lines_to_update:
            self._lines[line_to_update.order] = self._lines[line_to_update.order].create_updated(line_to_update)

        self._recreate_content()

    def update_content(self, content: str) -> None:
        self.content = content
        self.confidence = DEFAULT_CONFIDENCE
        self._lines = {
            FIRST_ELEMENT: Line(
                order=FIRST_ELEMENT,
                content=content,
                polygon=(),
                confidence=DEFAULT_CONFIDENCE,
                words=tuple(
                    Word(order=order, content=word_content, confidence=DEFAULT_CONFIDENCE, polygon=(), style=Style())
                    for order, word_content in enumerate(content.split())
                ),
            )
        }

    def _recreate_content(self) -> None:
        self.content = " ".join(line.content for line in self.lines)
        self.confidence = DEFAULT_CONFIDENCE
