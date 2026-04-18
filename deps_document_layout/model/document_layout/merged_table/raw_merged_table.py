from typing import TypedDict

from ..parsing_type import ParsingType

__all__ = ["RawTableReference", "RawMergedTable"]


class RawTableReference(TypedDict):
    page_number: int
    table_id: str


class RawMergedTable(TypedDict):
    parsing_type: ParsingType
    tables: list[RawTableReference]
