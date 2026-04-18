from typing import Any, Optional

from ......shared import Polygon
from .abstract_builder import AbstractLineBuilder
from .base_line_element import (
    Barcode,
    BarcodeBuilder,
    Formula,
    FormulaBuilder,
    SelectionMark,
    SelectionMarkBuilder,
    Signature,
    SignatureBuilder,
    Word,
    WordBuilder,
)
from .line import Line

__all__ = ["LineBuilder"]


class LineBuilder(AbstractLineBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._order: Optional[int] = None
        self._content: Optional[str] = None
        self._confidence: Optional[float] = None
        self._polygon: Optional[Polygon] = None
        self._words: list[Word] = []
        self._selection_marks: list[SelectionMark] = []
        self._barcodes: list[Barcode] = []
        self._signatures: list[Signature] = []
        self._formulas: list[Formula] = []

        self._line_element_order: int = -1

    def with_order(self, order: int) -> "LineBuilder":
        if self._order is None:
            self._order = order
        else:
            raise RuntimeError("Line order is already defined.")

        return self

    def with_content(self, content: str) -> "LineBuilder":
        if self._content is None:
            self._content = content
        else:
            raise RuntimeError("Line content is already defined")

        return self

    def with_confidence(self, confidence: float) -> "LineBuilder":
        if self._confidence is None:
            self._confidence = confidence
        else:
            raise RuntimeError("Line confidence is already defined.")

        return self

    def with_polygon(self, polygon: Polygon) -> "LineBuilder":
        if self._polygon is None:
            self._polygon = polygon
        else:
            raise RuntimeError("Line polygon is already defined.")

        return self

    def with_word(self) -> WordBuilder:
        return self._WordBuilder(parent=self).with_order(self._get_next_line_element_order())

    def with_selection_mark(self) -> SelectionMarkBuilder:
        return self._SelectionMarkBuilder(parent=self).with_order(self._get_next_line_element_order())

    def with_barcode(self) -> BarcodeBuilder:
        return self._BarcodeBuilder(parent=self).with_order(self._get_next_line_element_order())

    def with_formula(self) -> FormulaBuilder:
        return self._FormulaBuilder(parent=self).with_order(self._get_next_line_element_order())

    def with_signature(self) -> SignatureBuilder:
        return self._SignatureBuilder(parent=self).with_order(self._get_next_line_element_order())

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Line:
        return Line(
            order=self._order,
            content=self._content,
            polygon=self._polygon,
            confidence=self._confidence,
            words=tuple(self._words),
            selection_marks=tuple(self._selection_marks),
            barcodes=tuple(self._barcodes),
            signatures=tuple(self._signatures),
            formulas=tuple(self._formulas),
        )

    class _WordBuilder(WordBuilder):
        def _add_to_parent(self) -> None:
            self._parent._words.append(self._build())

    class _SelectionMarkBuilder(SelectionMarkBuilder):
        def _add_to_parent(self) -> None:
            self._parent._selection_marks.append(self._build())

    class _BarcodeBuilder(BarcodeBuilder):
        def _add_to_parent(self) -> None:
            self._parent._barcodes.append(self._build())

    class _FormulaBuilder(FormulaBuilder):
        def _add_to_parent(self) -> None:
            self._parent._formulas.append(self._build())

    class _SignatureBuilder(SignatureBuilder):
        def _add_to_parent(self) -> None:
            self._parent._signatures.append(self._build())

    def _get_next_line_element_order(self) -> int:
        self._line_element_order += 1

        return self._line_element_order
