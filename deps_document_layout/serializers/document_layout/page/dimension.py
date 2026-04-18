from typing import Any

from deps_document_layout.model.document_layout import Dimension

from ..configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedDimension"]


class SerializedDimension(ConfiguredBaseSerializer):
    width: int
    height: int
    unit: str

    @classmethod
    def from_model(cls, dimension: Dimension) -> "SerializedDimension":
        return cls(
            width=dimension.width,
            height=dimension.height,
            unit=dimension.unit,
        )

    def to_model(self) -> Dimension:
        return Dimension(width=self.width, height=self.height, unit=self.unit)

    def to_dict(self) -> dict[str, Any]:
        return {"width": self.width, "height": self.height, "unit": self.unit}
