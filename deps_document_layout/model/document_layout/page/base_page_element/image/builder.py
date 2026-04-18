from typing import Any, Optional

from .....shared import EntityId, Polygon
from ..builder import BasePageElementBuilder
from .abstract_builder import AbstractImageBuilder
from .image import Image

__all__ = ["ImageBuilder"]


class ImageBuilder(BasePageElementBuilder, AbstractImageBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._title: Optional[str] = None
        self._file_path: Optional[str] = None
        self._polygon: Optional[Polygon] = None
        self._description: Optional[str] = None

    def with_title(self, title: str) -> "ImageBuilder":
        if self._title is None:
            self._title = title
        else:
            raise RuntimeError("Image title is already defined.")

        return self

    def with_file_path(self, file_path: str) -> "ImageBuilder":
        if self._file_path is None:
            self._file_path = file_path
        else:
            raise RuntimeError("Image file path is already defined.")

        return self

    def with_polygon(self, polygon: Polygon) -> "ImageBuilder":
        if self._polygon is None:
            self._polygon = polygon
        else:
            raise RuntimeError("Image polygon is already defined.")

        return self

    def with_description(self, description: str) -> "ImageBuilder":
        if self._description is None:
            self._description = description
        else:
            raise RuntimeError("Image description is already defined.")

        return self

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Image:
        return Image(
            id_=EntityId() if self._id is None else self._id,
            order=self._order,
            title=self._title,
            file_path=self._file_path,
            polygon=self._polygon,
            description=self._description,
        )
