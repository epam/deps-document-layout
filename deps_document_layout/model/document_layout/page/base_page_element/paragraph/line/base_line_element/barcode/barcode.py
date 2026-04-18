from ........shared import Guard, ImmutableCheck, Polygon
from ..base_line_element import BaseLineElement

__all__ = ["Barcode"]


class Barcode(BaseLineElement):
    value = Guard[str](str, ImmutableCheck())
    kind = Guard[str](str, ImmutableCheck())

    def __init__(
        self,
        order: int,
        value: str,
        kind: str,
        confidence: float,
        polygon: Polygon,
    ) -> None:
        super().__init__(order, confidence, polygon)
        self.value = value
        self.kind = kind

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.order == other.order
            and self.value == other.value
            and self.kind == other.kind
            and self.confidence == other.confidence
            and self.polygon == other.polygon
        )

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.order = }, "
            f"{self.value = }, "
            f"{self.kind = }, "
            f"{self.confidence = }, "
            f"{self.polygon = }"
        )

    def clone(self) -> "Barcode":
        return self.__class__(
            order=self.order,
            value=self.value,
            kind=self.kind,
            confidence=self.confidence,
            polygon=self.polygon,
        )
