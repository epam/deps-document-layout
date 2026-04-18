from pydantic import Field

from ....configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedCellUpdateData"]


class SerializedCellUpdateData(ConfiguredBaseSerializer):
    content: str
    row_index: int = Field(..., alias="rowIndex")
    column_index: int = Field(..., alias="columnIndex")
