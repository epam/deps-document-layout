from typing import Optional

from ........shared import Guard, ImmutableCheck

__all__ = ["Style"]


class Style:
    background_color = Guard[str](str, ImmutableCheck())
    color = Guard[str](str, ImmutableCheck())
    bold = Guard[bool](bool, ImmutableCheck())
    italic = Guard[bool](bool, ImmutableCheck())
    handwritten = Guard[bool](bool, ImmutableCheck())
    font_type = Guard[str](str, ImmutableCheck())
    font_size = Guard[str](str, ImmutableCheck())
    underlined = Guard[bool](bool, ImmutableCheck())
    strikeout = Guard[bool](bool, ImmutableCheck())
    subscript = Guard[bool](bool, ImmutableCheck())
    superscript = Guard[bool](bool, ImmutableCheck())
    smallcaps = Guard[bool](bool, ImmutableCheck())

    def __init__(
        self,
        background_color: Optional[str] = None,
        color: Optional[str] = None,
        bold: bool = False,
        italic: bool = False,
        handwritten: bool = False,
        font_type: Optional[str] = None,
        font_size: Optional[str] = None,
        underlined: bool = False,
        strikeout: bool = False,
        subscript: bool = False,
        superscript: bool = False,
        smallcaps: bool = False,
    ) -> None:
        self.bold = bold
        self.italic = italic
        self.handwritten = handwritten
        self.underlined = underlined
        self.strikeout = strikeout
        self.subscript = subscript
        self.superscript = superscript
        self.smallcaps = smallcaps

        if background_color is not None:
            self.background_color = background_color
        if color is not None:
            self.color = color
        if font_type is not None:
            self.font_type = font_type
        if font_size is not None:
            self.font_size = font_size

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.background_color == other.background_color
            and self.color == other.color
            and self.bold == other.bold
            and self.italic == other.italic
            and self.handwritten == other.handwritten
            and self.font_type == other.font_type
            and self.font_size == other.font_size
            and self.underlined == other.underlined
            and self.strikeout == other.strikeout
            and self.subscript == other.subscript
            and self.superscript == other.superscript
            and self.smallcaps == other.smallcaps
        )

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}'>: "
            f"{self.background_color = }, "
            f"{self.color = }, "
            f"{self.bold = }, "
            f"{self.italic = }, "
            f"{self.handwritten = }, "
            f"{self.font_type = }, "
            f"{self.font_size = }, "
            f"{self.underlined = }, "
            f"{self.strikeout = }, "
            f"{self.subscript = }, "
            f"{self.superscript = }, "
            f"{self.smallcaps = }"
        )

    def clone(self) -> "Style":
        return self.__class__(
            background_color=self.background_color,
            color=self.color,
            bold=self.bold,
            italic=self.italic,
            handwritten=self.handwritten,
            font_type=self.font_type,
            font_size=self.font_size,
            underlined=self.underlined,
            strikeout=self.strikeout,
            subscript=self.subscript,
            superscript=self.superscript,
            smallcaps=self.smallcaps,
        )
