import pytest

from deps_document_layout.model import ParagraphBuilder, Point


def test_paragraph_builder(lines):
    order = 1
    content = "content"
    confidence = 0.7
    role = "role"
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))

    paragraph_builder = (
        ParagraphBuilder()
        .with_order(order)
        .with_content(content)
        .with_confidence(confidence)
        .with_role(role)
        .with_polygon(polygon)
    )

    for line in lines:
        paragraph_builder = (
            paragraph_builder.with_line()
            .with_content(line.content)
            .with_confidence(line.confidence)
            .with_polygon(line.polygon)
        )

        for word in line.words:
            paragraph_builder = (
                paragraph_builder.with_word()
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

        for selection_mark in line.selection_marks:
            paragraph_builder = (
                paragraph_builder.with_selection_mark()
                .with_state(selection_mark.state)
                .with_confidence(selection_mark.confidence)
                .with_polygon(selection_mark.polygon)
            )

        for barcode in line.barcodes:
            paragraph_builder = (
                paragraph_builder.with_barcode()
                .with_value(barcode.value)
                .with_kind(barcode.kind)
                .with_confidence(barcode.confidence)
                .with_polygon(barcode.polygon)
            )

        for formula in line.formulas:
            paragraph_builder = (
                paragraph_builder.with_formula()
                .with_value(formula.value)
                .with_kind(formula.kind)
                .with_confidence(formula.confidence)
                .with_polygon(formula.polygon)
            )

        for signature in line.signatures:
            paragraph_builder = (
                paragraph_builder.with_signature()
                .with_value(signature.value)
                .with_confidence(signature.confidence)
                .with_polygon(signature.polygon)
            )

    paragraph = paragraph_builder.build()

    assert paragraph.order == order
    assert paragraph.content == content
    assert paragraph.role == role
    assert paragraph.polygon == polygon
    assert paragraph.confidence == confidence
    assert paragraph.lines == lines


def test_paragraph_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        ParagraphBuilder().with_paragraph()
