from dataclasses import dataclass

__all__ = ["CellUpdateData"]


@dataclass
class CellUpdateData:
    content: str
    row_index: int
    column_index: int
