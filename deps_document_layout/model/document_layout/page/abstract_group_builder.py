__all__ = ["AbstractGroupBuilder"]

from abc import ABC

from deps_document_layout.model.document_layout.page.abstract_builder import (
    AbstractPageBuilder,
)


class AbstractGroupBuilder(AbstractPageBuilder, ABC):
    def with_element(self) -> "AbstractPageBuilder":
        self._add_element_to_parent()
        return self._parent.with_element()
