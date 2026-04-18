__all__ = [
    "BaseDocumentLayoutError",
    "PageNotFoundError",
    "ParagraphNotFoundError",
    "DocumentLayoutClonePageError",
    "ImageNotFoundError",
    "TableNotFoundError",
]


class BaseDocumentLayoutError(Exception):
    code = "base_document_layout_error"


class DocumentLayoutClonePageError(BaseDocumentLayoutError):
    code = "document_layout_clone_page_error"

    def __init__(self, detail: str) -> None:
        super().__init__(f"Document layout page cloning fails with {detail}.")


class PageNotFoundError(BaseDocumentLayoutError):
    code = "page_not_found"


class ParagraphNotFoundError(BaseDocumentLayoutError):
    code = "paragraph_not_found"


class ImageNotFoundError(BaseDocumentLayoutError):
    code = "image_not_found"


class TableNotFoundError(BaseDocumentLayoutError):
    code = "table_not_found"


class KeyValuePairNotFoundError(BaseDocumentLayoutError):
    code = "key_value_pair_not_found"
