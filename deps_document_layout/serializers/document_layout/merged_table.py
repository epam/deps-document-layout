from typing import Any

from pydantic import Field

from deps_document_layout.model.document_layout.merged_table import (
    MergedTable,
    TableReference,
)

from .configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedMergedTable"]

from ...model import ParsingType


class SerializedTableReference(ConfiguredBaseSerializer):
    page_number: int = Field(..., alias="pageNumber")
    table_id: str = Field(..., alias="tableId")

    @classmethod
    def from_model(cls, table_reference: TableReference) -> "SerializedTableReference":
        return cls(
            page_number=table_reference.page_number,
            table_id=table_reference.table_id,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "page_number": self.page_number,
            "table_id": self.table_id,
        }

    def to_model(self) -> TableReference:
        return TableReference(
            page_number=self.page_number,
            table_id=self.table_id,
        )


class SerializedMergedTable(ConfiguredBaseSerializer):
    parsing_type: ParsingType = Field(..., alias="parsingType")
    tables: list[SerializedTableReference]

    @classmethod
    def from_model(cls, merged_table: MergedTable) -> "SerializedMergedTable":
        return cls(
            parsing_type=merged_table.parsing_type,
            tables=[SerializedTableReference.from_model(table) for table in merged_table.tables],
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "parsing_type": self.parsing_type,
            "tables": [table.to_dict() for table in self.tables],
        }

    def to_model(self) -> MergedTable:
        return MergedTable(
            parsing_type=self.parsing_type,
            tables=[table.to_model() for table in self.tables],
        )
