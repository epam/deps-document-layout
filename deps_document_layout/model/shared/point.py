from .guards import Guard, ImmutableCheck, RangeCheck

__all__ = ["Point", "Polygon"]


class Point:
    x = Guard[float](float, ImmutableCheck(), RangeCheck(min_value=0, max_value=1))
    y = Guard[float](float, ImmutableCheck(), RangeCheck(min_value=0, max_value=1))

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"<class '{self.__class__.__name__}': {self.x = }, {self.y = }>"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.x == other.x and self.y == other.y


Polygon = tuple[Point, ...]
