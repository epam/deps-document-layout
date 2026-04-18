from typing import Optional

from .....shared import EntityId, Guard, Point, Polygon, RawPolygon
from ..base_page_element import BasePageElement

__all__ = ["Image"]


class Image(BasePageElement):
    title = Guard[str](str)
    file_path = Guard[str](str)
    polygon = Guard[Polygon](tuple)
    description = Guard[str](str)

    def __init__(
        self,
        id_: EntityId,
        order: int,
        file_path: str,
        polygon: Polygon,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> None:
        super().__init__(id_=id_, order=order)
        self.file_path = file_path
        self.polygon = polygon

        if title is not None:
            self.title = title
        if description is not None:
            self.description = description

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.id == other.id

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}': "
            f"{self.id = }, "
            f"{self.order = }, "
            f"{self.title = }, "
            f"{self.file_path = }, "
            f"{self.polygon = }, "
            f"{self.description = }>"
        )

    def clone(self) -> "Image":
        return self.__class__(
            id_=EntityId(),
            order=self.order,
            file_path=self.file_path,
            polygon=self.polygon,
            title=self.title,
            description=self.description,
        )

    def update(
        self,
        title: Optional[str] = None,
        description: Optional[str] = None,
        polygon: Optional[RawPolygon] = None,
        file_path: Optional[str] = None,
    ) -> None:
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if polygon is not None:
            image_coordinates: tuple[Point, ...] = tuple(
                Point(x=raw_point["x"], y=raw_point["y"]) for raw_point in polygon
            )
            self.polygon = image_coordinates
        if file_path is not None:
            self.file_path = file_path
