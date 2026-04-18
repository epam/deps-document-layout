from deps_document_layout.exceptions import BaseDocumentLayoutError

__all__ = ["IllegalArgumentError"]


class IllegalArgumentError(BaseDocumentLayoutError):
    code = "illegal_argument"
