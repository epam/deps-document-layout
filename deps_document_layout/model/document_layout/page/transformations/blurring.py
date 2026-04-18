from ....shared import Guard, ImmutableCheck

__all__ = ["Blurring"]


class Blurring:
    kernel = Guard[tuple[int, int]](tuple, ImmutableCheck())
    sigma = Guard[float](float, ImmutableCheck())

    def __init__(self, kernel: tuple[int, int], sigma: float) -> None:
        self.kernel = kernel
        self.sigma = sigma

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.kernel == other.kernel and self.sigma == other.sigma

    def __repr__(self) -> str:
        return f"<class '{self.__class__.__name__}'>: {self.kernel = }, {self.sigma = }"

    def clone(self) -> "Blurring":
        return self.__class__(kernel=self.kernel, sigma=self.sigma)
