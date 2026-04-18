from ....shared import Guard, ImmutableCheck

__all__ = ["Thresholding"]


class Thresholding:
    low_value = Guard[int](int, ImmutableCheck())
    high_value = Guard[int](int, ImmutableCheck())
    flag = Guard[int](int, ImmutableCheck())

    def __init__(self, low_value: int, high_value: int, flag: int) -> None:
        self.low_value = low_value
        self.high_value = high_value
        self.flag = flag

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.low_value == other.low_value
            and self.high_value == other.high_value
            and self.flag == other.flag
        )

    def __repr__(self) -> str:
        return f"<class '{self.__class__.__name__}'>: {self.low_value = }, {self.high_value = }, {self.flag = }"

    def clone(self) -> "Thresholding":
        return self.__class__(
            low_value=self.low_value,
            high_value=self.high_value,
            flag=self.flag,
        )
