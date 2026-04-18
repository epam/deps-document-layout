from ...shared import Guard, ImmutableCheck
from .raw_merged_table import RawTableReference

__all__ = ["TableReference"]


class TableReference:
    page_number = Guard[int](int, ImmutableCheck())
    table_id = Guard[str](str, ImmutableCheck())

    def __init__(self, page_number: int, table_id: str) -> None:
        self.page_number = page_number
        self.table_id = table_id

        self._validate()

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} page_number={self.page_number} table_id={self.table_id}>"

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.table_id == other.table_id
            and self.page_number == other.page_number
        )

    @classmethod
    def from_raw(cls, raw_table: RawTableReference) -> "TableReference":
        return cls(page_number=raw_table["page_number"], table_id=raw_table["table_id"])

    def clone(self, elements_id_map: dict[str, str]) -> "TableReference":
        return self.__class__(
            page_number=self.page_number,
            table_id=elements_id_map[self.table_id],
        )

    def _validate(self) -> None:
        if self.page_number < 0:
            raise ValueError("Page number must be greater than or equal to 0.")
