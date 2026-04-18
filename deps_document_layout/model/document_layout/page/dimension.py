from ...shared import Guard, ImmutableCheck, RangeCheck

__all__ = ["Dimension"]


class Dimension:
    width = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=1))
    height = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=1))
    unit = Guard[str](str, ImmutableCheck())

    def __init__(self, width: int, height: int, unit: str) -> None:
        self.width = width
        self.height = height
        self.unit = unit

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.width == other.width
            and self.height == other.height
            and self.unit == other.unit
        )

    def __repr__(self) -> str:
        return f"<class '{self.__class__.__name__}'>: {self.width = }, {self.height = }, {self.unit = }"

    def clone(self) -> "Dimension":
        return self.__class__(width=self.width, height=self.height, unit=self.unit)
