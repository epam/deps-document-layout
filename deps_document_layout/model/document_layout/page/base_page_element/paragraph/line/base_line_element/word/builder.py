from typing import Any, Optional

from ..builder import BaseLineElementBuilder
from .abstract_builder import AbstractWordBuilder
from .style import Style
from .word import Word

__all__ = ["WordBuilder"]


class WordBuilder(BaseLineElementBuilder, AbstractWordBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._content: Optional[str] = None
        self._style: Optional[Style] = None

    def with_content(self, content: str) -> "WordBuilder":
        if self._content is None:
            self._content = content
        else:
            raise RuntimeError("Word content is already defined.")

        return self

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
    ) -> "WordBuilder":
        if self._style is None:
            self._style = Style(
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
        else:
            raise RuntimeError("Word style is already defined.")

        return self

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> Word:
        return Word(
            order=self._order,
            content=self._content,
            style=self._style,
            confidence=self._confidence,
            polygon=self._polygon,
        )
