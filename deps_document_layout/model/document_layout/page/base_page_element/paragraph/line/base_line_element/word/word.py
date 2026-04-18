from ........shared import Guard, ImmutableCheck, Polygon
from ..base_line_element import BaseLineElement
from .style import Style

__all__ = ["Word"]


class Word(BaseLineElement):
    content = Guard[str](str, ImmutableCheck())
    style = Guard[Style](Style, ImmutableCheck())

    def __init__(
        self,
        order: int,
        content: str,
        confidence: float,
        polygon: Polygon,
        style: Style,
    ) -> None:
        super().__init__(order, confidence, polygon)
        self.content = content
        self.style = style

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.order == other.order
            and self.content == other.content
            and self.confidence == other.confidence
            and self.polygon == other.polygon
            and self.style == other.style
        )

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.order = }, "
            f"{self.content = }, "
            f"{self.confidence = }, "
            f"{self.polygon = }, "
            f"{self.style = }"
        )

    def clone(self) -> "Word":
        return self.__class__(
            order=self.order,
            content=self.content,
            confidence=self.confidence,
            polygon=self.polygon,
            style=self.style.clone(),
        )
