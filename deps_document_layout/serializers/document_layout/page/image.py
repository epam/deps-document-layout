from typing import Any, Optional

from pydantic import Field

from deps_document_layout.model import EntityId
from deps_document_layout.model.document_layout import Image

from ..configured_base_serializer import ConfiguredBaseSerializer
from ..point import SerializedPoint

__all__ = ["SerializedImage"]


class SerializedImage(ConfiguredBaseSerializer):
    id: str
    order: int
    title: Optional[str] = None
    file_path: str = Field(alias="filePath")
    polygon: list[SerializedPoint]
    description: Optional[str] = None

    @classmethod
    def from_model(cls, image: Image) -> "SerializedImage":
        return cls(
            id=image.id(),
            order=image.order,
            title=image.title,
            file_path=image.file_path,
            polygon=[SerializedPoint.from_model(point) for point in image.polygon],
            description=image.description,
        )

    def to_model(self) -> Image:
        return Image(
            id_=EntityId(self.id),
            order=self.order,
            title=self.title,
            file_path=self.file_path,
            polygon=tuple(point.to_model() for point in self.polygon),
            description=self.description,
        )

    def to_dict(self, page_id: str, parsing_type: str) -> dict[str, Any]:
        return {
            "id": self.id,
            "order": self.order,
            "title": self.title,
            "file_path": self.file_path,
            "polygon": [point.to_dict() for point in self.polygon],
            "description": self.description,
            "page_id": page_id,
            "parsing_type": parsing_type,
        }
