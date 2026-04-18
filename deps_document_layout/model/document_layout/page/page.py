from itertools import chain
from typing import Iterable, Optional, Union

from deps_document_layout.exceptions import (
    ImageNotFoundError,
    KeyValuePairNotFoundError,
    ParagraphNotFoundError,
    TableNotFoundError,
)

from ...shared import EntityId, Guard, ImmutableCheck, RangeCheck, RawPolygon
from ..dtos import ParsingFeature
from ..parsing_type import ParsingType
from .base_page_element import (
    CellUpdateData,
    Image,
    KeyValuePair,
    KeyValuePairUpdateData,
    LineUpdateData,
    Paragraph,
    Table,
)
from .dimension import Dimension
from .group import Group
from .language import Language
from .transformations import Transformations

__all__ = ["Page", "PageElement"]

PageElement = Union[Paragraph, Image, Table, KeyValuePair]


class Page:  # noqa: WPS214
    id = Guard[EntityId](EntityId, ImmutableCheck())
    page_number = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))
    parsing_type = Guard[ParsingType](ParsingType, ImmutableCheck())
    dimension = Guard[Dimension](Dimension, ImmutableCheck())
    languages = Guard[tuple[Language, ...]](tuple, ImmutableCheck())
    file_path = Guard[str](str, ImmutableCheck())
    transformations = Guard[Transformations](Transformations, ImmutableCheck())
    groups = Guard[tuple[Group]](tuple, ImmutableCheck())

    images = Guard[tuple[Image, ...]](tuple, ImmutableCheck())
    paragraphs = Guard[tuple[Paragraph, ...]](tuple, ImmutableCheck())
    tables = Guard[tuple[Table, ...]](tuple, ImmutableCheck())
    key_value_pairs = Guard[tuple[KeyValuePair, ...]](tuple, ImmutableCheck())

    def __init__(
        self,
        id_: EntityId,
        page_number: int,
        parsing_type: ParsingType,
        *,
        dimension: Optional[Dimension] = None,
        languages: Optional[tuple[Language, ...]] = None,
        file_path: Optional[str] = None,
        transformations: Optional[Transformations] = None,
        groups: Optional[tuple[Group, ...]] = None,
        images: Optional[tuple[Image, ...]] = None,
        paragraphs: Optional[tuple[Paragraph, ...]] = None,
        tables: Optional[tuple[Table, ...]] = None,
        key_value_pairs: Optional[tuple[KeyValuePair, ...]] = None,
    ) -> None:
        self.id = id_
        self.page_number = page_number
        self.parsing_type = parsing_type

        if dimension is not None:
            self.dimension = dimension

        if languages is not None:
            self.languages = languages

        if file_path is not None:
            self.file_path = file_path

        if transformations is not None:
            self.transformations = transformations

        self.images = () if images is None else tuple(sorted(images, key=lambda i: i.order))
        self.tables = () if tables is None else tuple(sorted(tables, key=lambda t: t.order))
        self.paragraphs = () if paragraphs is None else tuple(sorted(paragraphs, key=lambda p: p.order))
        self.key_value_pairs = (
            () if key_value_pairs is None else tuple(sorted(key_value_pairs, key=lambda kvp: kvp.order))
        )
        self.groups = () if groups is None else tuple(groups)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.id == other.id and self.parsing_type == other.parsing_type

    def __repr__(self) -> str:
        return (
            f"<class '{self.__class__.__name__}': {self.id() = }, "
            f"{self.page_number = }, "
            f"{self.parsing_type = }, "
            f"{self.dimension = }, "
            f"{self.languages = }, "
            f"{self.file_path = }, "
            f"{self.transformations = }, "
            f"{self.groups = }, "
            f"{self.images = }, "
            f"{self.paragraphs = }, "
            f"{self.tables = }, "
            f"{self.key_value_pairs = }>"
        )

    def __iter__(self) -> Iterable[PageElement]:
        return iter(self.get_elements())

    def get_elements(self) -> list[PageElement]:
        return sorted(
            chain(
                self.images,
                self.paragraphs,
                self.tables,
                self.key_value_pairs,
            ),
            key=lambda e: e.order,
        )

    def leave_only(self, features: set[ParsingFeature]) -> None:
        if ParsingFeature.IMAGES not in features:
            self._images = ()
        if ParsingFeature.TEXT not in features:
            self._paragraphs = ()
        if ParsingFeature.TABLES not in features:
            self._tables = ()
        if ParsingFeature.KEY_VALUE_PAIRS not in features:
            self._key_value_pairs = ()

    def update_image(
        self,
        image_id: EntityId,
        title: Optional[str] = None,
        description: Optional[str] = None,
        polygon: Optional[RawPolygon] = None,
        file_path: Optional[str] = None,
    ) -> None:
        if (image := self._images_mapping.get(image_id.value)) is None:
            raise ImageNotFoundError(f"Image with id {image_id.value} does not exist in the page.")

        image.update(
            title=title,
            description=description,
            polygon=polygon,
            file_path=file_path,
        )

    def paragraph_of_id(self, id_: EntityId) -> Optional[Paragraph]:
        return self._paragraphs_mapping.get(id_)

    def image_of_id(self, id_: str) -> Optional[Image]:
        return self._images_mapping.get(id_)

    def has_table(self) -> bool:
        return bool(self.tables)

    def clone(self, parsing_type: ParsingType) -> "Page":
        new_paragraphs = tuple(paragraph.clone() for paragraph in self.paragraphs)
        paragraphs_map = dict(
            zip(
                (par.id for par in self.paragraphs),
                (par.id for par in new_paragraphs),
            ),
        )
        new_images = tuple(image.clone() for image in self.images)
        new_tables = tuple(table.clone(paragraphs_map) for table in self.tables)
        new_key_value_pairs = tuple(kv_pair.clone(paragraphs_map) for kv_pair in self.key_value_pairs)

        ids_map = (
            dict(
                zip(
                    (elem.id for elem in chain(self.images, self.tables, self.key_value_pairs)),
                    (elem.id for elem in chain(new_images, new_tables, new_key_value_pairs)),
                ),
            )
            | paragraphs_map
        )

        return self.__class__(
            id_=EntityId(),
            page_number=self.page_number,
            parsing_type=parsing_type,
            dimension=self.dimension.clone(),
            languages=tuple(language.clone() for language in self.languages),
            file_path=self.file_path,
            transformations=self.transformations.clone(),
            groups=tuple(group.clone(ids_map) for group in self.groups),
            images=new_images,
            paragraphs=new_paragraphs,
            tables=new_tables,
            key_value_pairs=new_key_value_pairs,
        )

    def update_paragraph(self, paragraph_id: EntityId, lines_to_update: list[LineUpdateData]) -> None:
        paragraph = self._paragraph_of_id(paragraph_id)
        paragraph.update_lines(lines_to_update)

    def update_table(self, table_id: EntityId, cells_to_update: list[CellUpdateData]) -> None:
        table = self.table_of_id(table_id)
        table.update_cells(cells_to_update)

        for paragraph_id, content in table.get_paragraph_update_data(cells_to_update):
            self._update_paragraph_content(paragraph_id=paragraph_id, content=content)

    def update_key_value_pair(self, key_value_pair_id: EntityId, update_data: KeyValuePairUpdateData) -> None:
        kvp = self.key_value_pair_of_id(key_value_pair_id)
        if update_data.key:
            kvp.update_key(
                content=update_data.key.content,
                polygon=update_data.key.polygon,
            )
        if update_data.value:
            kvp.update_value(
                content=update_data.value.content,
                polygon=update_data.value.polygon,
            )

    def table_of_id(self, table_id: EntityId) -> Table:
        if table := self._tables_mapping.get(table_id):
            return table

        raise TableNotFoundError(f"Table {table_id()} not found")

    def key_value_pair_of_id(self, key_value_pair_id: EntityId) -> KeyValuePair:
        if kvp := self._key_value_pairs_mapping.get(key_value_pair_id):
            return kvp
        raise KeyValuePairNotFoundError(f"KeyValuePair {key_value_pair_id} not found")

    @property
    def _paragraphs_mapping(self) -> dict[EntityId, Paragraph]:
        return {paragraph.id: paragraph for paragraph in self.paragraphs}

    @property
    def _tables_mapping(self) -> dict[EntityId, Table]:
        return {table.id: table for table in self.tables}

    def _paragraph_of_id(self, paragraph_id: EntityId) -> Paragraph:
        if paragraph := self._paragraphs_mapping.get(paragraph_id):
            return paragraph

        raise ParagraphNotFoundError(f"Paragraph {paragraph_id()} not found")

    @property
    def _images_mapping(self) -> dict[str, Image]:
        return {image.id(): image for image in self.images}

    def _update_paragraph_content(self, paragraph_id: EntityId, content: str) -> None:
        paragraph = self._paragraph_of_id(paragraph_id)
        paragraph.update_content(content)

    @property
    def _key_value_pairs_mapping(self) -> dict[EntityId, KeyValuePair]:
        return {kvp.id: kvp for kvp in self.key_value_pairs}
