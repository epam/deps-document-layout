from typing import Optional, TypedDict

__all__ = ["RawBlurring", "RawTransformations"]


class RawBlurring(TypedDict):
    kernel: list[int]
    sigma: float


class RawTransformations(TypedDict):
    blurring: Optional[RawBlurring]
    grayscaling: bool
    orientation: Optional[str]
    angle: Optional[float]
    thresholding: Optional[dict[str, int]]
