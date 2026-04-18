from dataclasses import dataclass
from typing import Optional

from .....shared import Polygon

__all__ = ["KeyValuePairElementUpdateData", "KeyValuePairUpdateData"]


@dataclass
class KeyValuePairElementUpdateData:
    content: Optional[str] = None
    polygon: Optional[Polygon] = None


@dataclass
class KeyValuePairUpdateData:
    key: Optional[KeyValuePairElementUpdateData] = None
    value: Optional[KeyValuePairElementUpdateData] = None
