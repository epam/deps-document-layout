from typing import Optional

from pydantic import Field

from deps_document_layout.model import EntityId, ParsingType
from deps_document_layout.model.document_layout import Page

from ..configured_base_serializer import ConfiguredBaseSerializer
from .dimension import SerializedDimension
from .group import SerializedGroup
from .image import SerializedImage
from .key_value_pair import SerializedKeyValuePair
from .language import SerializedLanguage
from .paragraph import SerializedParagraph
from .table import SerializedTable
from .transformations import SerializedTransformations

__all__ = ["SerializedPage"]


class SerializedPage(ConfiguredBaseSerializer):
    id: str
    page_number: int = Field(..., alias="pageNumber")
    parsing_type: str = Field(..., alias="parsingType")
    dimension: Optional[SerializedDimension] = None
    languages: Optional[list[SerializedLanguage]] = None
    file_path: Optional[str] = Field(None, alias="filePath")
    transformations: Optional[SerializedTransformations] = None

    images: list[SerializedImage]
    paragraphs: list[SerializedParagraph]
    tables: list[SerializedTable]
    key_value_pairs: list[SerializedKeyValuePair] = Field(..., alias="keyValuePairs")
    groups: list[SerializedGroup] = Field(default_factory=list)

    @classmethod
    def from_model(cls, page: Page) -> "SerializedPage":
        return cls(
            id=page.id(),
            page_number=page.page_number,
            parsing_type=page.parsing_type,
            dimension=SerializedDimension.from_model(page.dimension) if page.dimension is not None else None,
            languages=[SerializedLanguage.from_model(lang) for lang in page.languages]
            if page.languages is not None
            else None,
            file_path=page.file_path if page.file_path is not None else None,
            transformations=SerializedTransformations.from_model(page.transformations)
            if page.transformations is not None
            else None,
            images=[SerializedImage.from_model(image) for image in page.images],
            paragraphs=[SerializedParagraph.from_model(paragraph) for paragraph in page.paragraphs],
            tables=[SerializedTable.from_model(table) for table in page.tables],
            key_value_pairs=[SerializedKeyValuePair.from_model(kvp) for kvp in page.key_value_pairs],
            groups=[SerializedGroup.from_model(group) for group in page.groups],
        )

    def to_model(self) -> Page:
        return Page(
            id_=EntityId(self.id),
            page_number=self.page_number,
            parsing_type=ParsingType(self.parsing_type),
            dimension=self.dimension.to_model() if self.dimension else None,
            languages=tuple(lang.to_model() for lang in self.languages) if self.languages else None,
            file_path=self.file_path if self.file_path else None,
            transformations=self.transformations.to_model() if self.transformations else None,
            images=tuple(image.to_model() for image in self.images),
            paragraphs=tuple(paragraph.to_model() for paragraph in self.paragraphs),
            tables=tuple(table.to_model() for table in self.tables),
            key_value_pairs=tuple(kvp.to_model() for kvp in self.key_value_pairs),
            groups=tuple(group.to_model() for group in self.groups),
        )
