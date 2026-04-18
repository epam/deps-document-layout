from typing import TypedDict

__all__ = ["RawPolygon", "RawPoint"]


class RawPoint(TypedDict):
    x: float
    y: float


RawPolygon = tuple[RawPoint, ...]
