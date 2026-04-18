import pytest

from deps_document_layout.model import Point, Style, WordBuilder


def test_word_builder():
    content = "content"
    order = 4
    confidence = 0.5
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))
    style = Style(
        background_color="black",
        color="white",
        bold=True,
        italic=False,
        handwritten=True,
        font_type="font_type",
        font_size="5px",
        underlined=False,
        strikeout=False,
        subscript=False,
        superscript=True,
        smallcaps=False,
    )

    word = (
        WordBuilder()
        .with_order(order)
        .with_content(content)
        .with_style(
            background_color=style.background_color,
            color=style.color,
            bold=style.bold,
            italic=style.italic,
            handwritten=style.handwritten,
            font_type=style.font_type,
            font_size=style.font_size,
            underlined=style.underlined,
            strikeout=style.strikeout,
            subscript=style.subscript,
            superscript=style.superscript,
            smallcaps=style.smallcaps,
        )
        .with_confidence(confidence)
        .with_polygon(polygon)
        .build()
    )

    assert word.order == order
    assert word.content == content
    assert word.style == style
    assert word.confidence == confidence
    assert word.polygon == polygon


def test_word_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        WordBuilder().with_formula()
