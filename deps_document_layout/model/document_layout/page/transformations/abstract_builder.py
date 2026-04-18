from abc import ABC

from ..abstract_builder import AbstractPageBuilder

__all__ = ["AbstractTransformationsBuilder"]


class AbstractTransformationsBuilder(AbstractPageBuilder, ABC):
    def with_blurring(self, kernel: tuple[int, int], sigma: float) -> "AbstractTransformationsBuilder":
        self._add_element_to_parent()

        return self._parent.with_blurring(kernel=kernel, sigma=sigma)

    def with_grayscaling(self) -> "AbstractTransformationsBuilder":
        self._add_element_to_parent()

        return self._parent.with_grayscaling()

    def with_thresholding(self, low_value: int, high_value: int, flag: int) -> "AbstractTransformationsBuilder":
        self._add_element_to_parent()

        return self._parent.with_thresholding(low_value=low_value, high_value=high_value, flag=flag)

    def with_orientation(self, orientation: str) -> "AbstractTransformationsBuilder":
        self._add_element_to_parent()

        return self._parent.with_orientation(orientation)

    def with_angle(self, angle: float) -> "AbstractTransformationsBuilder":
        self._add_element_to_parent()

        return self._parent.with_angle(angle)
