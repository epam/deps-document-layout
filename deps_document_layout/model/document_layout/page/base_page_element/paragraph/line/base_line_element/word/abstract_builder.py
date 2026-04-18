from abc import ABC
from typing import Optional

from ..abstract_builder import AbstractBaseLineElementBuilder

__all__ = ["AbstractWordBuilder"]


class AbstractWordBuilder(AbstractBaseLineElementBuilder, ABC):
    def with_content(self, content: str) -> "AbstractWordBuilder":
        self._add_element_to_parent()

        return self._parent.with_content(content)

    def with_style(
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
    ) -> "AbstractWordBuilder":
        self._add_element_to_parent()

        return self._parent.with_style(
            background_color=background_color,
            color=color,
            bold=bold,
            italic=italic,
            handwritten=handwritten,
            font_type=font_type,
            font_size=font_size,
            underlined=underlined,
            strikeout=strikeout,
            subscript=subscript,
            superscript=superscript,
            smallcaps=smallcaps,
        )
