from abc import ABC

from .......shared import Guard, ImmutableCheck, Polygon, RangeCheck

__all__ = ["BaseLineElement"]


class BaseLineElement(ABC):
    order = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))
    confidence = Guard[float](float, ImmutableCheck(), RangeCheck(min_value=0, max_value=1))
    polygon = Guard[Polygon](tuple, ImmutableCheck())

    def __init__(
        self,
        order: int,
        confidence: float,
        polygon: Polygon,
    ) -> None:
        self.order = order
        self.confidence = confidence
        self.polygon = polygon
