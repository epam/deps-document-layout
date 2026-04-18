from typing import Optional

from ..shared import EntityId, TenantId
from .document_layout import DocumentLayout
from .events import DocumentLayoutCreated

__all__ = ["DocumentLayoutFactory"]


class DocumentLayoutFactory:
    @staticmethod
    def make_document_layout(tenant_id: str, id_: Optional[str] = None) -> DocumentLayout:
        return DocumentLayout(
            id_=EntityId(id_),
            tenant_id=TenantId(tenant_id),
            events=[DocumentLayoutCreated(id=id_, tenant_id=tenant_id)],
        )
