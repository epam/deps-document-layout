from abc import ABC, abstractmethod
from typing import Optional

from ..document_layout import DocumentLayout
from ..dtos import DocumentLayoutFeaturesFilter, LayoutWishList
from ..page import Page
from .types import RawInsertPagesData

__all__ = ["IDocumentLayoutRepository"]


class IDocumentLayoutRepository(ABC):
    @abstractmethod
    def save(self, layout: DocumentLayout) -> None:
        ...

    @abstractmethod
    def save_raw_pages(self, raw_pages: RawInsertPagesData) -> None:
        ...

    @abstractmethod
    def save_cloned_user_defined_document_layout(self, document_layout: DocumentLayout) -> None:
        ...

    @abstractmethod
    def layout_of_id(
        self, layout_id: str, tenant_id: str, filtering: DocumentLayoutFeaturesFilter
    ) -> Optional[DocumentLayout]:
        ...

    @abstractmethod
    def is_layout_exists(self, layout_id: str, tenant_id: str) -> bool:
        ...

    @abstractmethod
    def delete(self, document_layout: DocumentLayout) -> None:
        ...

    @abstractmethod
    def find_document_layout_pages_with_amount(
        self,
        document_layout_id: str,
        tenant_id: str,
        filtering: DocumentLayoutFeaturesFilter,
    ) -> tuple[list[Page], int]:
        ...

    @abstractmethod
    def partial_layout_of_id(
        self,
        layout_id: str,
        tenant_id: str,
        wish_list: LayoutWishList,
    ) -> Optional[DocumentLayout]:
        ...
