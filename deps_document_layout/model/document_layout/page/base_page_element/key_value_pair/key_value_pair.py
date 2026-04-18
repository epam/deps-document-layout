from typing import Optional

from .....shared import EntityId, Guard, Polygon, RangeCheck
from ..base_page_element import BasePageElement
from .element import KeyValuePairElement

__all__ = ["KeyValuePair"]


class KeyValuePair(BasePageElement):
    key = Guard[KeyValuePairElement](KeyValuePairElement)
    value = Guard[KeyValuePairElement](KeyValuePairElement)
    confidence = Guard[float](float, RangeCheck(min_value=0, max_value=1))

    def __init__(
        self,
        id_: EntityId,
        order: int,
        key: KeyValuePairElement,
        confidence: float,
        value: Optional[KeyValuePairElement] = None,
    ) -> None:
        super().__init__(id_=id_, order=order)
        self.key = key
        self.confidence = confidence

        if value is not None:
            self.value = value

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.id == other.id

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.id = }, "
            f"{self.order = }, "
            f"{self.key = }, "
            f"{self.value = }, "
            f"{self.confidence = }"
        )

    def clone(self, paragraphs_map: dict[EntityId, EntityId]) -> "KeyValuePair":
        return self.__class__(
            id_=EntityId(),
            order=self.order,
            key=self.key.clone(paragraphs_map),
            confidence=self.confidence,
            value=self.value.clone(paragraphs_map) if self.value else None,
        )

    def update_key(self, content: Optional[str] = None, polygon: Optional[Polygon] = None) -> None:
        self.key = self.key.create_updated(content=content, polygon=polygon)

    def update_value(self, content: Optional[str] = None, polygon: Optional[Polygon] = None) -> None:
        if self.value is not None:
            self.value = self.value.create_updated(content=content, polygon=polygon)
        else:
            self.value = KeyValuePairElement(content=content, polygon=polygon, paragraph_id=None)
