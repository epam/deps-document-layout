from typing import Any, Optional

from pydantic import Field

from deps_document_layout.model.document_layout import (
    Blurring,
    Thresholding,
    Transformations,
)

from ..configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedBlurring", "SerializedThresholding", "SerializedTransformations"]


class SerializedBlurring(ConfiguredBaseSerializer):
    kernel: list[int]
    sigma: float

    @classmethod
    def from_model(cls, blurring: Blurring) -> "SerializedBlurring":
        return cls(
            kernel=blurring.kernel,
            sigma=blurring.sigma,
        )

    def to_model(self) -> Blurring:
        return Blurring(kernel=tuple(self.kernel), sigma=self.sigma)

    def to_dict(self) -> dict[str, Any]:
        return {"kernel": self.kernel, "sigma": self.sigma}


class SerializedThresholding(ConfiguredBaseSerializer):
    low_value: int = Field(..., alias="lowValue")
    high_value: int = Field(..., alias="highValue")
    flag: int

    @classmethod
    def from_model(cls, thresholding: Thresholding) -> "SerializedThresholding":
        return cls(
            low_value=thresholding.low_value,
            high_value=thresholding.high_value,
            flag=thresholding.flag,
        )

    def to_model(self) -> Thresholding:
        return Thresholding(low_value=self.low_value, high_value=self.high_value, flag=self.flag)

    def to_dict(self) -> dict[str, int]:
        return {"low_value": self.low_value, "high_value": self.high_value, "flag": self.flag}


class SerializedTransformations(ConfiguredBaseSerializer):
    thresholding: Optional[SerializedThresholding] = None
    blurring: Optional[SerializedBlurring] = None
    grayscaling: bool = False
    orientation: Optional[str] = None
    angle: Optional[float] = None

    @classmethod
    def from_model(cls, transformations: Transformations) -> "SerializedTransformations":
        thresholding = (
            None
            if transformations.thresholding is None
            else SerializedThresholding.from_model(transformations.thresholding)
        )
        blurring = None if transformations.blurring is None else SerializedBlurring.from_model(transformations.blurring)

        return cls(
            thresholding=thresholding,
            blurring=blurring,
            grayscaling=transformations.grayscaling,
            orientation=transformations.orientation,
            angle=transformations.angle,
        )

    def to_model(self) -> Transformations:
        return Transformations(
            thresholding=self.thresholding.to_model() if self.thresholding is not None else None,
            blurring=self.blurring.to_model() if self.blurring is not None else None,
            grayscaling=self.grayscaling,
            orientation=self.orientation,
            angle=self.angle,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "thresholding": self.thresholding.to_dict() if self.thresholding else None,
            "blurring": self.blurring.to_dict() if self.blurring else None,
            "grayscaling": self.grayscaling,
            "orientation": self.orientation,
            "angle": self.angle,
        }
