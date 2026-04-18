import pytest

from deps_document_layout.model import LineBuilder, Point


def test_line_builder(
    words,
    selection_marks,
    barcodes,
    formulas,
    signatures,
):
    order = 4
    content = "content"
    confidence = 0.6
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))

    line_builder = (
        LineBuilder().with_order(order).with_content(content).with_confidence(confidence).with_polygon(polygon)
    )

    for word in words:
        line_builder = (
            line_builder.with_word()
            .with_content(word.content)
            .with_confidence(word.confidence)
            .with_polygon(word.polygon)
            .with_style(
                background_color=word.style.background_color,
                color=word.style.color,
                bold=word.style.bold,
                italic=word.style.italic,
                handwritten=word.style.handwritten,
                font_type=word.style.font_type,
                font_size=word.style.font_size,
                underlined=word.style.underlined,
                strikeout=word.style.strikeout,
                subscript=word.style.subscript,
                superscript=word.style.superscript,
                smallcaps=word.style.smallcaps,
            )
        )

    for selection_mark in selection_marks:
        line_builder = (
            line_builder.with_selection_mark()
            .with_state(selection_mark.state)
            .with_confidence(selection_mark.confidence)
            .with_polygon(selection_mark.polygon)
        )

    for barcode in barcodes:
        line_builder = (
            line_builder.with_barcode()
            .with_value(barcode.value)
            .with_kind(barcode.kind)
            .with_confidence(barcode.confidence)
            .with_polygon(barcode.polygon)
        )

    for formula in formulas:
        line_builder = (
            line_builder.with_formula()
            .with_value(formula.value)
            .with_kind(formula.kind)
            .with_confidence(formula.confidence)
            .with_polygon(formula.polygon)
        )

    for signature in signatures:
        line_builder = (
            line_builder.with_signature()
            .with_value(signature.value)
            .with_confidence(signature.confidence)
            .with_polygon(signature.polygon)
        )

    line = line_builder.build()

    assert line.order == order
    assert line.content == content
    assert line.confidence == confidence
    assert line.polygon == polygon
    assert line.words == words
    assert line.selection_marks == selection_marks
    assert line.barcodes == barcodes
    assert line.formulas == formulas
    assert line.signatures == signatures


def test_line_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        LineBuilder().with_line()
