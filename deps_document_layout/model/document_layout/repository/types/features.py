from typing import Optional, TypedDict

from .line_elements import (
    RawBarcode,
    RawFormula,
    RawSelectionMark,
    RawSignature,
    RawWord,
)

__all__ = [
    "RawImage",
    "RawLine",
    "RawKeyValuePair",
    "RawParagraph",
    "RawCell",
    "RawTable",
    "RawKeyValueElement",
]


class RawKeyValueElement(TypedDict):
    content: str
    polygon: list[dict[str, float]]
    paragraph_id: Optional[str]


class RawKeyValuePair(TypedDict):
    id: str
    order_num: int
    key: RawKeyValueElement
    value: Optional[RawKeyValueElement]
    confidence: float
    page_id: str
    parsing_type: str


class RawImage(TypedDict):
    id: str
    order_num: int
    title: Optional[str]
    file_path: str
    polygon: list[dict[str, float]]
    description: Optional[str]
    page_id: str
    parsing_type: str


class RawLine(TypedDict):
    order: int
    content: str
    confidence: Optional[float]
    polygon: list[dict[str, float]]
    words: list[RawWord]
    selection_marks: list[RawSelectionMark]
    barcodes: list[RawBarcode]
    formulas: list[RawFormula]
    signatures: list[RawSignature]


class RawParagraph(TypedDict):
    id: str
    order_num: int
    content: str
    confidence: Optional[float]
    role: Optional[str]
    polygon: list[dict[str, float]]
    lines: list[RawLine]
    page_id: str
    parsing_type: str


class RawCell(TypedDict):
    content: str
    kind: Optional[str]
    column_index: int
    column_span: int
    row_index: int
    row_span: int
    polygon: list[dict[str, float]]
    paragraph_id: Optional[str]


class RawTable(TypedDict):
    id: str
    order_num: int
    cells: list[RawCell]
    confidence: Optional[float]
    column_count: int
    row_count: int
    polygon: list[dict[str, float]]
    page_id: str
    parsing_type: str
