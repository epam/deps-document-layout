from ....configured_base_serializer import ConfiguredBaseSerializer
from ....point import SerializedPoint

__all__ = ["SerializedBaseLineElement"]


class SerializedBaseLineElement(ConfiguredBaseSerializer):
    order: int
    confidence: float
    polygon: list[SerializedPoint]
