from deps_document_layout.model.shared import Point

from .configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedPoint"]


class SerializedPoint(ConfiguredBaseSerializer):
    x: float
    y: float

    @classmethod
    def from_model(cls, point: Point) -> "SerializedPoint":
        return cls(x=point.x, y=point.y)

    def to_model(self) -> Point:
        return Point(self.x, self.y)

    def to_dict(self) -> dict[str, float]:
        return {"x": self.x, "y": self.y}
