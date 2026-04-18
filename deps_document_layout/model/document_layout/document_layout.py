import logging
from collections import defaultdict
from copy import deepcopy
from itertools import chain
from typing import Generic, Iterator, Optional, TypeVar

from deps_document_layout.exceptions import PageNotFoundError

from ...exceptions import DocumentLayoutClonePageError
from ..shared import EntityId, Guard, ImmutableCheck, RawPolygon, TenantId
from .dtos import ParsingFeature
from .merged_table import MergedTable, RawMergedTable, TableReference
from .page import (
    CellUpdateData,
    KeyValuePairUpdateData,
    LineUpdateData,
    Page,
    PageBuilder,
    Paragraph,
)
from .parsing_type import ParsingType

__all__ = ["DocumentLayout", "ParsingFeatures"]

T = TypeVar("T")
ParsingFeatures = dict[ParsingType, set[ParsingFeature]]
MergedTables = dict[ParsingType, list[MergedTable]]


class DocumentLayout(Generic[T]):
    id = Guard[EntityId](EntityId, ImmutableCheck())
    tenant_id = Guard[TenantId](TenantId, ImmutableCheck())
    pages = Guard[list[Page]](list, ImmutableCheck())
    parsing_features = Guard[ParsingFeatures](dict, ImmutableCheck())
    merged_tables = Guard[MergedTables](dict, ImmutableCheck())

    def __init__(
        self,
        id_: EntityId,
        tenant_id: TenantId,
        *,
        parsing_features: Optional[ParsingFeatures] = None,
        merged_tables: Optional[MergedTables] = None,
        pages: Optional[list[Page]] = None,
        events: Optional[list[T]] = None,
    ) -> None:
        self.id = id_
        self.tenant_id = tenant_id
        self.pages = [] if pages is None else sorted(pages, key=lambda i: (i.page_number, i.parsing_type))
        self.parsing_features = {} if parsing_features is None else parsing_features
        self.merged_tables = defaultdict(list) if merged_tables is None else defaultdict(list, merged_tables)

        self._events = [] if events is None else events

        self._logger = logging.getLogger(self.__class__.__name__)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.id == other.id

    def __iter__(self) -> Iterator[Page]:
        return iter(self.pages)

    def __repr__(self) -> str:
        return "\n".join(
            (
                f"<class '{self.__class__.__name__}':",
                f"{self.id = },",
                f"{self.tenant_id = },",
                f"{self.parsing_features = },",
                f"{self.merged_tables = },",
                f"{self.pages = },",
                f"{self._events = }>",
            )
        )

    @property
    def events(self) -> Optional[list[T]]:
        return self._events  # type: ignore

    def add_page(self) -> PageBuilder:
        return self._PageBuilder(parent=self)

    def clear(self) -> None:
        self.pages.clear()

    def clear_merged_tables(self, parsing_type: Optional[ParsingType] = None) -> None:
        if parsing_type:
            if self.merged_tables.get(parsing_type) is not None:
                del self.merged_tables[parsing_type]
        else:
            self.merged_tables.clear()

    def retain_merged_tables_only_for(self, parsing_type: ParsingType) -> None:
        parsing_types_to_delete = [k for k in self.merged_tables.keys() if k != parsing_type]
        for parsing_type_to_delete in parsing_types_to_delete:
            del self.merged_tables[parsing_type_to_delete]

    def update_parsing_features(self, parsing_type: ParsingType, features: set[ParsingFeature]) -> None:
        parsing_features = self.parsing_features.get(parsing_type, set())
        parsing_features.update(features)
        self.parsing_features[parsing_type] = parsing_features

    def has_features(self, parsing_type: ParsingType, features: set[ParsingFeature]) -> bool:
        existing_parsing_features = self.parsing_features.get(parsing_type)
        if existing_parsing_features is not None:
            return features.issubset(existing_parsing_features)

        return False

    def leave_only(self, features: set[ParsingFeature]) -> None:
        for page in self.pages:
            page.leave_only(features)

    def paragraph_of_id(self, id_: EntityId) -> Optional[Paragraph]:
        for page in self.pages:
            if paragraph := page.paragraph_of_id(id_):
                return paragraph

    def register_merged_tables(self, raw_table: RawMergedTable) -> MergedTable:
        merged_table = MergedTable(
            parsing_type=raw_table["parsing_type"],
            tables=[TableReference.from_raw(raw_table) for raw_table in raw_table["tables"]],
        )

        self._check_merged_table_type_validness(merged_table.parsing_type)
        self._check_tables_existence(merged_table)

        if merged_table not in self.merged_tables[merged_table.parsing_type]:
            self.merged_tables[merged_table.parsing_type].append(merged_table)

        return merged_table

    def update_paragraph(
        self,
        page_id: EntityId,
        paragraph_id: EntityId,
        lines_to_update: list[LineUpdateData],
    ) -> None:
        page = self.page_of_id(page_id)
        page.update_paragraph(paragraph_id=paragraph_id, lines_to_update=lines_to_update)

    def update_image(
        self,
        page_id: EntityId,
        image_id: EntityId,
        title: Optional[str] = None,
        description: Optional[str] = None,
        polygon: Optional[RawPolygon] = None,
        file_path: Optional[str] = None,
    ) -> None:
        page = self.page_of_id(page_id)

        page.update_image(
            image_id=image_id,
            title=title,
            description=description,
            polygon=polygon,
            file_path=file_path,
        )

    def update_table(self, page_id: EntityId, table_id: EntityId, cells_to_update: list[CellUpdateData]) -> None:
        page = self.page_of_id(page_id)
        page.update_table(table_id=table_id, cells_to_update=cells_to_update)

    def update_key_value_pair(
        self,
        page_id: EntityId,
        key_value_pair_id: EntityId,
        update_data: KeyValuePairUpdateData,
    ) -> None:
        page = self.page_of_id(page_id)
        page.update_key_value_pair(key_value_pair_id=key_value_pair_id, update_data=update_data)

    def page_of_id(self, page_id: EntityId) -> Page:
        if page := next(filter(lambda p: p.id == page_id, self.pages), None):
            return page

        raise PageNotFoundError(f"Page {page_id} not found")

    def clone_pages_with_new_parsing_type(
        self, original_parsing_type: ParsingType, new_parsing_type: ParsingType
    ) -> None:
        self._check_clone_pages_validness(
            original_parsing_type=original_parsing_type,
            new_parsing_type=new_parsing_type,
        )
        pages_for_clone = deepcopy([page for page in self.pages if page.parsing_type == original_parsing_type])

        self.clear()

        for page in pages_for_clone:
            self.pages.append(page.clone(new_parsing_type))

        self._clone_merged_tables(
            pages_for_clone=pages_for_clone,
            original_parsing_type=original_parsing_type,
            new_parsing_type=new_parsing_type,
        )

        self.parsing_features[new_parsing_type] = deepcopy(
            self.parsing_features[original_parsing_type],
        )

    def _check_clone_pages_validness(
        self,
        original_parsing_type: ParsingType,
        new_parsing_type: ParsingType,
    ) -> None:
        error_message = None
        if original_parsing_type not in self.parsing_features:
            error_message = f"DocumentLayout {self.id()} hasn't had ParsingType: {original_parsing_type}"
        if new_parsing_type != ParsingType.USER_DEFINED and new_parsing_type in self.parsing_features:
            error_message = f"DocumentLayout {self.id()} with ParsingType: {new_parsing_type} has already exists."

        if error_message:
            self._logger.error(error_message)
            raise DocumentLayoutClonePageError(error_message)

    def _clone_merged_tables(
        self,
        pages_for_clone: list[Page],
        original_parsing_type: ParsingType,
        new_parsing_type: ParsingType,
    ) -> None:
        elements_id_map = dict(
            zip(
                (table.id() for page in chain(pages_for_clone) for table in page.tables),
                (table.id() for page in chain(self.pages) for table in page.tables),
            ),
        )
        for merged_table in self.merged_tables[original_parsing_type]:
            self.merged_tables[new_parsing_type].append(
                merged_table.clone(elements_id_map=elements_id_map, parsing_type=new_parsing_type),
            )
        self.clear_merged_tables(original_parsing_type)

    def _check_merged_table_type_validness(self, parsing_type: ParsingType) -> None:
        if not self.has_features(parsing_type, {ParsingFeature.TABLES}):
            raise RuntimeError(
                f"Parsing type {parsing_type} can't be part of Merged Table, ",
                "as it does not exist in the document layout!",
            )

    def _check_tables_existence(self, merged_table: MergedTable) -> None:
        for table_ref in merged_table.tables:
            if not self._table_exists(type_=merged_table.parsing_type, table_ref=table_ref):
                raise RuntimeError(
                    f"Table reference {table_ref} can't be part of Merged Table, ",
                    "as it does not exist in the document layout!",
                )

    def _table_exists(self, type_: ParsingType, table_ref: TableReference) -> bool:
        if (page := self._page_by_number(of_type=type_, page_number=table_ref.page_number)) is None:
            return False

        return table_ref.table_id in {table.id() for table in page.tables}

    def _page_by_number(self, of_type: ParsingType, page_number: int) -> Optional[Page]:
        return next(
            filter(
                lambda page: page.page_number == page_number and page.parsing_type == of_type,
                self.pages,
            ),
            None,
        )

    def _add_page(self, page: Page) -> None:
        self.pages.append(page)

    class _PageBuilder(PageBuilder):
        def _add_to_parent(self) -> None:
            self._parent._add_page(self._build())
