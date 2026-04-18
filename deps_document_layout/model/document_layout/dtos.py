from dataclasses import dataclass, field
from enum import Enum
from functools import cached_property
from itertools import chain
from typing import Optional

from .parsing_type import ParsingType

__all__ = [
    "DocumentLayoutFeaturesFilter",
    "ParsingFeature",
    "PageBatch",
    "LayoutWishList",
    "PageWishList",
]

DEFAULT_BATCH_INDEX = 0
DEFAULT_BATCH_SIZE = 1


class ParsingFeature(str, Enum):
    TABLES = "tables"
    IMAGES = "images"
    KEY_VALUE_PAIRS = "kvps"
    TEXT = "text"


@dataclass
class PageBatch:
    index: int = DEFAULT_BATCH_INDEX
    size: int = DEFAULT_BATCH_SIZE


@dataclass
class DocumentLayoutFeaturesFilter:
    parsing_type: ParsingType
    features: set[ParsingFeature] = field(default_factory=set)
    page_batch: Optional[PageBatch] = None


@dataclass(frozen=True)
class PageWishList:
    page_id: str
    table_ids: Optional[list[str]] = None
    image_ids: Optional[list[str]] = None
    paragraph_ids: Optional[list[str]] = None
    key_value_pair_ids: Optional[list[str]] = None


@dataclass(frozen=True)
class LayoutWishList:
    parsing_type: ParsingType = ParsingType.USER_DEFINED
    pages: Optional[list[PageWishList]] = None

    @cached_property
    def page_ids(self) -> list[str]:
        return [p.page_id for p in self.pages or []]

    @cached_property
    def table_ids(self) -> list[str]:
        return list(chain.from_iterable(p.table_ids or [] for p in self.pages or []))

    @cached_property
    def image_ids(self) -> list[str]:
        return list(chain.from_iterable(p.image_ids or [] for p in self.pages or []))

    @cached_property
    def paragraph_ids(self) -> list[str]:
        return list(chain.from_iterable(p.paragraph_ids or [] for p in self.pages or []))

    @cached_property
    def key_value_pairs_ids(self) -> list[str]:
        return list(chain.from_iterable(p.key_value_pair_ids or [] for p in self.pages or []))

    @cached_property
    def features(self) -> set[ParsingFeature]:
        features = set()

        if self.table_ids:
            features.add(ParsingFeature.TABLES)
        if self.image_ids:
            features.add(ParsingFeature.IMAGES)
        if self.paragraph_ids or self.has_features_requiring_paragraphs():
            features.add(ParsingFeature.TEXT)
        if self.key_value_pairs_ids:
            features.add(ParsingFeature.KEY_VALUE_PAIRS)

        if not features:
            return self._all_features

        return features

    def has_features_requiring_paragraphs(self) -> bool:
        return bool(self.table_ids or self.key_value_pairs_ids)

    @cached_property
    def _all_features(self) -> set[ParsingFeature]:
        return set(ParsingFeature)
