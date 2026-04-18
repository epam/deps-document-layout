from typing import Any, Optional

from .abstract_builder import AbstractTransformationsBuilder
from .blurring import Blurring
from .thresholding import Thresholding
from .transformations import Transformations

__all__ = ["TransformationsBuilder"]


class TransformationsBuilder(AbstractTransformationsBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._thresholding: Optional[Thresholding] = None
        self._blurring: Optional[Blurring] = None
        self._grayscaling: bool = False
        self._orientation: Optional[str] = None
        self._angle: Optional[float] = None

    def with_blurring(self, kernel: tuple[int, int], sigma: float) -> "TransformationsBuilder":
        if self._blurring is None:
            self._blurring = Blurring(kernel=kernel, sigma=sigma)
        else:
            raise RuntimeError("Transformations blurring is already defined.")

        return self

    def with_grayscaling(self) -> "TransformationsBuilder":
        if self._grayscaling:
            raise RuntimeError("Transformations grayscaling is already defined.")
        else:
            self._grayscaling = True

        return self

    def with_thresholding(self, low_value: int, high_value: int, flag: int) -> "TransformationsBuilder":
        if self._thresholding is None:
            self._thresholding = Thresholding(low_value=low_value, high_value=high_value, flag=flag)
        else:
            raise RuntimeError("Transformations thresholding is already defined.")

        return self

    def with_orientation(self, orientation: str) -> "TransformationsBuilder":
        if self._orientation is None:
            self._orientation = orientation
        else:
            raise RuntimeError("Transformations orientation is already defined.")

        return self

    def with_angle(self, angle: float) -> "TransformationsBuilder":
        if self._angle is None:
            self._angle = angle
        else:
            raise RuntimeError("Transformations angle is already defined.")

        return self

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Transformations:
        return Transformations(
            thresholding=self._thresholding,
            blurring=self._blurring,
            grayscaling=self._grayscaling,
            orientation=self._orientation,
            angle=self._angle,
        )
