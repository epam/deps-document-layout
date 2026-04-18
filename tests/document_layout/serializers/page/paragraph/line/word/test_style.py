from deps_document_layout.model.document_layout import Style
from deps_document_layout.serializers.document_layout import SerializedStyle


def test_from_model__success(words):
    style = Style(
        background_color="white",
        color="black",
        bold=True,
        italic=True,
        handwritten=False,
        font_type="Calibri",
        font_size="14pt",
        underlined=False,
        strikeout=False,
        subscript=False,
        superscript=False,
        smallcaps=True,
    )

    result = SerializedStyle.from_model(style)

    assert result.background_color == style.background_color
    assert result.color == style.color
    assert result.bold == style.bold
    assert result.italic == style.italic
    assert result.handwritten == style.handwritten
    assert result.font_size == style.font_size
    assert result.font_type == style.font_type
    assert result.underlined == style.underlined
    assert result.strikeout == style.strikeout
    assert result.subscript == style.subscript
    assert result.superscript == style.superscript
    assert result.smallcaps == style.smallcaps
    assert result.dict(by_alias=True) == {
        "backgroundColor": "white",
        "bold": True,
        "color": "black",
        "fontSize": "14pt",
        "fontType": "Calibri",
        "handwritten": False,
        "italic": True,
        "smallcaps": True,
        "strikeout": False,
        "subscript": False,
        "superscript": False,
        "underlined": False,
    }


def test_to_dict__success(style_dict):
    result = SerializedStyle(**style_dict).to_dict()

    assert result["background_color"] == style_dict["backgroundColor"]
    assert result["color"] == style_dict["color"]
    assert result["bold"] == style_dict["bold"]
    assert result["italic"] == style_dict["italic"]
    assert result["handwritten"] == style_dict["handwritten"]
    assert result["font_size"] == style_dict["fontSize"]
    assert result["font_type"] == style_dict["fontType"]
    assert result["underlined"] == style_dict["underlined"]
    assert result["strikeout"] == style_dict["strikeout"]
    assert result["subscript"] == style_dict["subscript"]
    assert result["superscript"] == style_dict["superscript"]
    assert result["smallcaps"] == style_dict["smallcaps"]
