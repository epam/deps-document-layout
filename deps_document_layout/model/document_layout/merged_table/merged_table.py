from ...shared import Guard, ImmutableCheck
from ..parsing_type import ParsingType
from .table_reference import TableReference

__all__ = ["MergedTable"]


class MergedTable:
    parsing_type = Guard[ParsingType](ParsingType, ImmutableCheck())
    tables = Guard[list[TableReference]](list, ImmutableCheck())

    def __init__(self, parsing_type: ParsingType, tables: list[TableReference]) -> None:
        self.parsing_type = parsing_type
        self.tables = tables

        self._sort_tables_by_page_number()

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} type={self.parsing_type} tables={self.tables}>"

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.parsing_type == other.parsing_type
            and self.tables == other.tables
        )

    def clone(
        self,
        elements_id_map: dict[str, str],
        parsing_type: ParsingType,
    ) -> "MergedTable":
        return self.__class__(
            parsing_type=parsing_type,
            tables=[table.clone(elements_id_map) for table in self.tables],
        )

    def _sort_tables_by_page_number(self) -> None:
        self.tables.sort(key=lambda table: table.page_number)
