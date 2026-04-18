from abc import ABC

from ..abstract_builder import AbstractBuilder

__all__ = ["AbstractDocumentLayoutBuilder"]


class AbstractDocumentLayoutBuilder(AbstractBuilder, ABC):
    def with_id(self, id_: str) -> "AbstractDocumentLayoutBuilder":
        self._add_element_to_parent()

        return self._parent.with_id(id_)

    def with_tenant_id(self, tenant_id: str) -> "AbstractDocumentLayoutBuilder":
        self._add_element_to_parent()

        return self._parent.with_tenant_id(tenant_id)

    def with_page(self) -> "AbstractDocumentLayoutBuilder":
        self._add_element_to_parent()

        return self._parent.with_page()
