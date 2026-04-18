from typing import TypedDict

from .features import RawImage, RawKeyValuePair, RawParagraph, RawTable
from .group import RawGroup
from .transformation import RawTransformations

__all__ = [
    "RawInsertPagesData",
    "RawDimension",
    "RawLanguage",
    "RawPageToDB",
    "RawPageFromDB",
]


class RawDimension(TypedDict):
    width: int
    height: int
    unit: str


class RawLanguage(TypedDict):
    language_code: str
    confidence: float


class RawPageToDB(TypedDict):
    id: str
    page_number: int
    parsing_type: str
    dimension: RawDimension
    languages: list[RawLanguage]
    file_path: str
    transformations: RawTransformations
    document_layout_id: str
    groups: list[RawGroup]


class RawPageFromDB(TypedDict):
    id: str
    page_number: int
    parsing_type: str
    dimension: RawDimension
    languages: list[RawLanguage]
    file_path: str
    transformations: RawTransformations
    document_layout_id: str
    groups: list[RawGroup]
    images: list[RawImage]
    paragraphs: list[RawParagraph]
    tables: list[RawTable]
    key_value_pairs: list[RawKeyValuePair]


class RawInsertPagesData(TypedDict):
    pages: list[RawPageToDB]
    images: list[RawImage]
    paragraphs: list[RawParagraph]
    tables: list[RawTable]
    key_value_pairs: list[RawKeyValuePair]
