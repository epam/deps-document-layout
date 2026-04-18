from typing import Any, Optional

from pydantic import Field

from deps_document_layout.model.document_layout import Style, Word

from ....configured_base_serializer import ConfiguredBaseSerializer
from ....point import SerializedPoint
from .base_line_element import SerializedBaseLineElement

__all__ = ["SerializedStyle", "SerializedWord"]


class SerializedStyle(ConfiguredBaseSerializer):
    background_color: Optional[str] = Field(default=None, alias="backgroundColor")
    color: Optional[str] = None
    bold: bool = False
    italic: bool = False
    handwritten: bool = False
    font_type: Optional[str] = Field(default=None, alias="fontType")
    font_size: Optional[str] = Field(default=None, alias="fontSize")
    underlined: bool = False
    strikeout: bool = False
    subscript: bool = False
    superscript: bool = False
    smallcaps: bool = False

    @classmethod
    def from_model(cls, style: Style) -> "SerializedStyle":
        return cls(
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

    def to_model(self) -> Style:
        return Style(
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

    def to_dict(self) -> dict[str, Any]:
        return {
            "background_color": self.background_color,
            "color": self.color,
            "bold": self.bold,
            "italic": self.italic,
            "handwritten": self.handwritten,
            "font_type": self.font_type,
            "font_size": self.font_size,
            "underlined": self.underlined,
            "strikeout": self.strikeout,
            "subscript": self.subscript,
            "superscript": self.superscript,
            "smallcaps": self.smallcaps,
        }


class SerializedWord(SerializedBaseLineElement):
    content: str
    style: SerializedStyle

    @classmethod
    def from_model(cls, word: Word) -> "SerializedWord":
        return cls(
            order=word.order,
            confidence=word.confidence,
            polygon=[SerializedPoint.from_model(point) for point in word.polygon],
            content=word.content,
            style=SerializedStyle.from_model(word.style),
        )

    def to_model(self) -> Word:
        return Word(
            order=self.order,
            confidence=self.confidence,
            polygon=tuple(p.to_model() for p in self.polygon),
            content=self.content,
            style=self.style.to_model(),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "order": self.order,
            "confidence": self.confidence,
            "polygon": [point.to_dict() for point in self.polygon],
            "content": self.content,
            "style": self.style.to_dict(),
        }
