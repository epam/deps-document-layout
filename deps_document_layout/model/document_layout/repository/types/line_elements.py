from typing import Optional, TypedDict

__all__ = ["RawBaseLineElement", "RawSelectionMark", "RawBarcode", "RawFormula", "RawSignature", "RawStyle", "RawWord"]


class RawBaseLineElement(TypedDict):
    order: int
    confidence: float
    polygon: list[dict[str, float]]


class RawSelectionMark(RawBaseLineElement):
    state: str


class RawBarcode(RawBaseLineElement):
    value: str
    kind: str


class RawFormula(RawBaseLineElement):
    value: str
    kind: str


class RawSignature(RawBaseLineElement):
    value: str


class RawStyle(TypedDict):
    background_color: Optional[str]
    color: Optional[str]
    bold: bool
    italic: bool
    handwritten: bool
    font_type: Optional[str]
    font_size: Optional[str]
    underlined: bool
    strikeout: bool
    subscript: bool
    superscript: bool
    smallcaps: bool


class RawWord(RawBaseLineElement):
    content: str
    style: RawStyle
