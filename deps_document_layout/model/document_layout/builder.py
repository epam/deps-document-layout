from typing import Any, Optional

from ..shared import EntityId, TenantId
from .abstract_builder import AbstractDocumentLayoutBuilder
from .document_layout import DocumentLayout
from .page import Page, PageBuilder

__all__ = ["DocumentLayoutBuilder"]


class DocumentLayoutBuilder(AbstractDocumentLayoutBuilder):
    def __init__(self, *, parent: Optional[Any] = None):
        super().__init__(parent=parent)

        self._id: Optional[EntityId] = None
        self._tenant_id: Optional[TenantId] = None
        self._pages: list[Page] = []

    def with_id(self, id_: str) -> "DocumentLayoutBuilder":
        if self._id is None:
            self._id = EntityId(id_)
        else:
            raise RuntimeError("Document layout id is already defined.")

        return self

    def with_tenant_id(self, tenant_id: str) -> "DocumentLayoutBuilder":
        if self._tenant_id is None:
            self._tenant_id = TenantId(tenant_id)
        else:
            raise RuntimeError("Document layout tenant id is already defined.")

        return self

    def with_page(self) -> PageBuilder:
        return self._PageBuilder(parent=self)

    def _add_to_parent(self) -> None:
        pass

    def _build(self) -> DocumentLayout:
        return DocumentLayout(
            id_=EntityId() if self._id is None else self._id,
            tenant_id=self._tenant_id,
            pages=self._pages,
        )

    class _PageBuilder(PageBuilder):
        def _add_to_parent(self) -> None:
            self._parent._pages.append(self._build())
