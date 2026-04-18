from dataclasses import dataclass

from ......shared import Polygon

__all__ = ["LineUpdateData"]


@dataclass
class LineUpdateData:
    content: str
    polygon: Polygon
    order: int
