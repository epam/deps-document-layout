from ........shared import Guard, ImmutableCheck, Polygon
from ..base_line_element import BaseLineElement

__all__ = ["SelectionMark"]


class SelectionMark(BaseLineElement):
    state = Guard[str](str, ImmutableCheck())

    def __init__(
        self,
        order: int,
        state: str,
        confidence: float,
        polygon: Polygon,
    ) -> None:
        super().__init__(order, confidence, polygon)
        self.state = state

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.order == other.order
            and self.state == other.state
            and self.confidence == other.confidence
            and self.polygon == other.polygon
        )

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.order = }, "
            f"{self.state = }, "
            f"{self.confidence = }, "
            f"{self.polygon = }"
        )

    def clone(self) -> "SelectionMark":
        return self.__class__(
            order=self.order,
            state=self.state,
            confidence=self.confidence,
            polygon=self.polygon,
        )
