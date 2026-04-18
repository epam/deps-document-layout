from typing import Any

from pydantic import Field

from deps_document_layout.model import (
    DocumentLayout,
    EntityId,
    ParsingFeature,
    ParsingType,
    RawImage,
    RawInsertPagesData,
    RawKeyValuePair,
    RawPageToDB,
    RawParagraph,
    RawTable,
    TenantId,
)

from .configured_base_serializer import ConfiguredBaseSerializer
from .merged_table import SerializedMergedTable
from .page import SerializedPage

__all__ = ["SerializedDocumentLayout", "SerializedParsingFeatures", "SerializedDocumentLayoutInfo"]

SerializedParsingFeatures = dict[str, list[str]]
SerializedMergedTables = dict[str, list[SerializedMergedTable]]


class SerializedDocumentLayoutInfo(ConfiguredBaseSerializer):
    id: str = Field(..., alias="documentLayoutId")
    parsing_features: SerializedParsingFeatures = Field(..., alias="parsingFeatures")
    merged_tables: SerializedMergedTables = Field(None, alias="mergedTables")

    @classmethod
    def from_model(cls, document_layout: DocumentLayout) -> "SerializedDocumentLayoutInfo":
        return cls(
            id=document_layout.id(),
            parsing_features=document_layout.parsing_features,
            merged_tables={
                parsing_type: [SerializedMergedTable.from_model(table) for table in merged_tables]
                for parsing_type, merged_tables in document_layout.merged_tables.items()
            },
        )

    def to_model(self, tenant_id: str) -> DocumentLayout:
        parsing_features = (
            {
                ParsingType(parsing_type): {ParsingFeature(parsing_feature) for parsing_feature in parsing_features}
                for parsing_type, parsing_features in self.parsing_features.items()
            }
            if self.parsing_features is not None
            else None
        )
        merged_tables = (
            {
                ParsingType(parsing_type): [table.to_model() for table in merged_tables]
                for parsing_type, merged_tables in self.merged_tables.items()
            }
            if self.merged_tables is not None
            else None
        )
        return DocumentLayout(
            id_=EntityId(self.id),
            tenant_id=TenantId(tenant_id),
            merged_tables=merged_tables,
            parsing_features=parsing_features,
        )


class SerializedDocumentLayout(SerializedDocumentLayoutInfo):
    pages: list[SerializedPage]

    @classmethod
    def from_model(cls, document_layout: DocumentLayout) -> "SerializedDocumentLayout":
        return cls(
            id=document_layout.id(),
            parsing_features=document_layout.parsing_features,
            merged_tables={
                parsing_type: [SerializedMergedTable.from_model(table) for table in merged_tables]
                for parsing_type, merged_tables in document_layout.merged_tables.items()
            },
            pages=[SerializedPage.from_model(page) for page in document_layout.pages],
        )

    def to_model(self, tenant_id: str) -> DocumentLayout:
        info = super().to_model(tenant_id)
        pages = [page.to_model() for page in self.pages] if self.pages is not None else None

        return DocumentLayout(
            id_=info.id,
            tenant_id=info.tenant_id,
            parsing_features=info.parsing_features,
            merged_tables=info.merged_tables,
            pages=pages,
        )

    def to_dict(self, tenant_id: str) -> dict[str, Any]:
        return {
            "document_layout": {
                "id": self.id,
                "tenant_id": tenant_id,
                "parsing_features": self.parsing_features,
                "merged_tables": {
                    parsing_type: [table.to_dict() for table in merged_tables]
                    for parsing_type, merged_tables in self.merged_tables.items()
                },
            },
            "pages": self._pages_to_dict(),
        }

    def _pages_to_dict(self) -> RawInsertPagesData:
        raw_pages: list[RawPageToDB] = []
        raw_images: list[RawImage] = []
        raw_paragraphs: list[RawParagraph] = []
        raw_key_value_pairs: list[RawKeyValuePair] = []
        raw_tables: list[RawTable] = []

        for page in self.pages:
            page_id = page.id
            parsing_type = page.parsing_type
            raw_pages.append(
                RawPageToDB(
                    id=page_id,
                    page_number=page.page_number,
                    parsing_type=parsing_type,
                    dimension=page.dimension.to_dict(),
                    languages=[languages.to_dict() for languages in page.languages],
                    file_path=page.file_path,
                    transformations=page.transformations.to_dict(),
                    document_layout_id=self.id,
                    groups=[group.to_dict() for group in page.groups],
                ),
            )
            raw_images.extend(image.to_dict(page_id=page_id, parsing_type=parsing_type) for image in page.images)
            raw_paragraphs.extend(
                paragraph.to_dict(page_id=page_id, parsing_type=parsing_type) for paragraph in page.paragraphs
            )
            raw_key_value_pairs.extend(
                kvp.to_dict(page_id=page_id, parsing_type=parsing_type) for kvp in page.key_value_pairs
            )
            raw_tables.extend(table.to_dict(page_id=page_id, parsing_type=parsing_type) for table in page.tables)

        return RawInsertPagesData(
            pages=raw_pages,
            images=raw_images,
            paragraphs=raw_paragraphs,
            key_value_pairs=raw_key_value_pairs,
            tables=raw_tables,
        )
