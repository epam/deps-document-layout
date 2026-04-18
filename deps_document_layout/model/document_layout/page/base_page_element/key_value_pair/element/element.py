from typing import Optional

from ......shared import EntityId, Guard, ImmutableCheck, Polygon

__all__ = ["KeyValuePairElement"]


class KeyValuePairElement:
    content = Guard[str](str, ImmutableCheck())
    polygon = Guard[Polygon](tuple, ImmutableCheck())
    paragraph_id = Guard[EntityId](EntityId, ImmutableCheck())

    def __init__(self, content: str, polygon: Polygon, paragraph_id: Optional[EntityId] = None) -> None:
        self.content = content
        self.polygon = polygon

        if paragraph_id is not None:
            self.paragraph_id = paragraph_id

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.content == other.content
            and self.polygon == other.polygon
            and self.paragraph_id == other.paragraph_id
        )

    def __repr__(self) -> str:
        return f"<class '{self.__class__.__name__}'>: {self.content = }, {self.polygon = }, {self.paragraph_id = }"

    def clone(self, paragraphs_map: dict[EntityId, EntityId]) -> "KeyValuePairElement":
        return self.__class__(
            content=self.content,
            polygon=self.polygon,
            paragraph_id=paragraphs_map.get(self.paragraph_id),
        )

    def create_updated(self, content: Optional[str] = None, polygon: Optional[Polygon] = None) -> "KeyValuePairElement":
        return KeyValuePairElement(
            content=content if content is not None else self.content,
            polygon=polygon if polygon is not None else self.polygon,
            paragraph_id=self.paragraph_id,
        )
