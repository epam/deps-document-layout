from pydantic import Field

from ....configured_base_serializer import ConfiguredBaseSerializer
from ....point import SerializedPoint

__all__ = ["SerializedLineUpdateData"]


class SerializedLineUpdateData(ConfiguredBaseSerializer):
    content: str
    order: int = Field(..., ge=0)
    polygon: list[SerializedPoint] = Field(default_factory=list)
