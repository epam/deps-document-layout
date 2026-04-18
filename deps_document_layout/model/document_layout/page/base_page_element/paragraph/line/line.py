from typing import Optional

from deps_document_layout.constants import DEFAULT_CONFIDENCE

from ......shared import Guard, ImmutableCheck, Polygon, RangeCheck
from .base_line_element import Barcode, Formula, SelectionMark, Signature, Style, Word
from .line_update_data import LineUpdateData

__all__ = ["Line"]


class Line:
    order = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))
    content = Guard[str](str, ImmutableCheck())
    confidence = Guard[float](float, ImmutableCheck(), RangeCheck(min_value=0, max_value=1))
    polygon = Guard[Polygon](tuple, ImmutableCheck())

    words = Guard[tuple[Word, ...]](tuple, ImmutableCheck())
    selection_marks = Guard[tuple[SelectionMark, ...]](tuple, ImmutableCheck())
    barcodes = Guard[tuple[Barcode, ...]](tuple, ImmutableCheck())
    formulas = Guard[tuple[Formula, ...]](tuple, ImmutableCheck())
    signatures = Guard[tuple[Signature, ...]](tuple, ImmutableCheck())

    def __init__(
        self,
        order: int,
        content: str,
        polygon: Polygon,
        confidence: Optional[float] = None,
        *,
        words: tuple[Word, ...] = (),
        selection_marks: tuple[SelectionMark, ...] = (),
        barcodes: tuple[Barcode, ...] = (),
        formulas: tuple[Formula, ...] = (),
        signatures: tuple[Signature, ...] = (),
    ) -> None:
        self.order = order
        self.content = content
        self.polygon = polygon

        if confidence is not None:
            self.confidence = confidence

        self.words = words
        self.selection_marks = selection_marks
        self.barcodes = barcodes
        self.formulas = formulas
        self.signatures = signatures

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.order == other.order
            and self.content == other.content
            and self.polygon == other.polygon
            and self.confidence == other.confidence
            and self.words == other.words
            and self.selection_marks == other.selection_marks
            and self.barcodes == other.barcodes
            and self.formulas == other.formulas
            and self.signatures == other.signatures
        )

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.order = }, "
            f"{self.content = }, "
            f"{self.polygon = }, "
            f"{self.confidence = }, "
            f"{self.words = }, "
            f"{self.selection_marks = }, "
            f"{self.barcodes = }, "
            f"{self.formulas = }, "
            f"{self.signatures = }"
        )

    def clone(self) -> "Line":
        return self.__class__(
            order=self.order,
            content=self.content,
            polygon=self.polygon,
            confidence=self.confidence,
            words=tuple(word.clone() for word in self.words),
            selection_marks=tuple(selection_mark.clone() for selection_mark in self.selection_marks),
            barcodes=tuple(barcode.clone() for barcode in self.barcodes),
            formulas=tuple(formula.clone() for formula in self.formulas),
            signatures=tuple(signature.clone() for signature in self.signatures),
        )

    def create_updated(self, line_to_update: LineUpdateData) -> "Line":
        return self.__class__(
            order=self.order,
            content=line_to_update.content,
            polygon=line_to_update.polygon or self.polygon,
            confidence=DEFAULT_CONFIDENCE,
            words=tuple(
                Word(order=order, content=content, confidence=DEFAULT_CONFIDENCE, polygon=(), style=Style())
                for order, content in enumerate(line_to_update.content.split())
            ),
        )
