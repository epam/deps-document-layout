from typing import Optional

from ....shared import Guard, ImmutableCheck
from .blurring import Blurring
from .thresholding import Thresholding

__all__ = ["Transformations"]


class Transformations:
    thresholding = Guard[Thresholding](Thresholding, ImmutableCheck())
    blurring = Guard[Blurring](Blurring, ImmutableCheck())
    grayscaling = Guard[bool](bool, ImmutableCheck())
    orientation = Guard[str](str, ImmutableCheck())
    angle = Guard[float](float, ImmutableCheck())

    def __init__(
        self,
        thresholding: Optional[Thresholding] = None,
        blurring: Optional[Blurring] = None,
        grayscaling: bool = False,
        orientation: Optional[str] = None,
        angle: Optional[float] = None,
    ) -> None:
        self.grayscaling = grayscaling

        if thresholding is not None:
            self.thresholding = thresholding
        if blurring is not None:
            self.blurring = blurring
        if orientation is not None:
            self.orientation = orientation
        if angle is not None:
            self.angle = angle

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.thresholding == other.thresholding
            and self.blurring == other.blurring
            and self.grayscaling == other.grayscaling
            and self.orientation == other.orientation
            and self.angle == other.angle
        )

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}': "
            f"{self.thresholding = }, "
            f"{self.blurring = }, "
            f"{self.grayscaling = }, "
            f"{self.orientation = }, "
            f"{self.angle = }>"
        )

    def clone(self) -> "Transformations":
        return self.__class__(
            thresholding=self.thresholding.clone() if self.thresholding else None,
            blurring=self.blurring.clone() if self.blurring else None,
            grayscaling=self.grayscaling,
            orientation=self.orientation,
            angle=self.angle,
        )
