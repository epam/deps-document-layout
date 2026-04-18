from ........shared import Guard, ImmutableCheck, Polygon
from ..base_line_element import BaseLineElement

__all__ = ["Signature"]


class Signature(BaseLineElement):
    value = Guard[str](str, ImmutableCheck())

    def __init__(
        self,
        order: int,
        value: str,
        confidence: float,
        polygon: Polygon,
    ) -> None:
        super().__init__(order, confidence, polygon)
        self.value = value

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.order == other.order
            and self.value == other.value
            and self.confidence == other.confidence
            and self.polygon == other.polygon
        )

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.order = }, "
            f"{self.value = }, "
            f"{self.confidence = }, "
            f"{self.polygon = }"
        )

    def clone(self) -> "Signature":
        return self.__class__(
            order=self.order,
            value=self.value,
            confidence=self.confidence,
            polygon=self.polygon,
        )
