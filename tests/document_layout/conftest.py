from copy import deepcopy
from uuid import uuid4

import pytest

from deps_document_layout.model import (
    Barcode,
    Blurring,
    Cell,
    Dimension,
    EntityId,
    Formula,
    Group,
    Image,
    KeyValuePair,
    KeyValuePairElement,
    Language,
    Line,
    Page,
    Paragraph,
    ParsingType,
    Point,
    SelectionMark,
    Signature,
    Style,
    Table,
    Thresholding,
    Transformations,
    Word,
)
from tests.data.document_layout import document_layout, merged_table

FIRST_ELEMENT: int = 0


@pytest.fixture
def first_page_id() -> EntityId:
    return EntityId(uuid4().hex)


@pytest.fixture
def second_page_id() -> EntityId:
    return EntityId(uuid4().hex)


@pytest.fixture
def words() -> tuple[Word, ...]:
    return (
        Word(
            order=0,
            content="word1",
            confidence=0.5,
            polygon=(Point(x=0.0, y=0.0), Point(x=0.1, y=0.1)),
            style=Style(color="black"),
        ),
        Word(
            order=1,
            content="word2",
            confidence=0.5,
            polygon=(Point(x=0.1, y=0.0), Point(x=0.2, y=0.1)),
            style=Style(color="black"),
        ),
        Word(
            order=2,
            content="word3",
            confidence=0.5,
            polygon=(Point(x=0.0, y=0.0), Point(x=0.1, y=0.1)),
            style=Style(color="black"),
        ),
        Word(
            order=3,
            content="word4",
            confidence=0.5,
            polygon=(Point(x=0.1, y=0.0), Point(x=0.2, y=0.1)),
            style=Style(color="black"),
        ),
    )


@pytest.fixture
def selection_marks() -> tuple[SelectionMark, ...]:
    return (
        SelectionMark(
            order=4,
            state="checked",
            confidence=0.5,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        SelectionMark(
            order=5,
            state="unchecked",
            confidence=0.5,
            polygon=(Point(x=0.3, y=0.0), Point(x=0.4, y=0.1)),
        ),
        SelectionMark(
            order=6,
            state="checked",
            confidence=0.5,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        SelectionMark(
            order=7,
            state="unchecked",
            confidence=0.5,
            polygon=(Point(x=0.3, y=0.0), Point(x=0.4, y=0.1)),
        ),
    )


@pytest.fixture
def barcodes() -> tuple[Barcode, ...]:
    return (
        Barcode(
            order=8,
            value="barcode1",
            kind="kind",
            confidence=0.5,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        Barcode(
            order=9,
            value="barcode2",
            kind="kind",
            confidence=0.5,
            polygon=(Point(x=0.4, y=0.0), Point(x=0.9, y=0.1)),
        ),
        Barcode(
            order=10,
            value="barcode3",
            kind="kind",
            confidence=0.5,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        Barcode(
            order=11,
            value="barcode4",
            kind="kind",
            confidence=0.5,
            polygon=(Point(x=0.4, y=0.0), Point(x=0.9, y=0.1)),
        ),
    )


@pytest.fixture
def formulas() -> tuple[Formula, ...]:
    return (
        Formula(
            order=12,
            value="formula1",
            kind="kind",
            confidence=0.5,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        Formula(
            order=13,
            value="formula2",
            kind="kind",
            confidence=0.5,
            polygon=(Point(x=0.4, y=0.0), Point(x=0.9, y=0.1)),
        ),
        Formula(
            order=14,
            value="formula3",
            kind="kind",
            confidence=0.5,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        Formula(
            order=15,
            value="formula4",
            kind="kind",
            confidence=0.5,
            polygon=(Point(x=0.4, y=0.0), Point(x=0.9, y=0.1)),
        ),
    )


@pytest.fixture
def signatures() -> tuple[Signature, ...]:
    return (
        Signature(
            order=16,
            value="signature1",
            confidence=0.5,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        Signature(
            order=17,
            value="signature2",
            confidence=0.5,
            polygon=(Point(x=0.4, y=0.0), Point(x=0.9, y=0.1)),
        ),
        Signature(
            order=18,
            value="signature3",
            confidence=0.5,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        Signature(
            order=19,
            value="signature4",
            confidence=0.5,
            polygon=(Point(x=0.4, y=0.0), Point(x=0.9, y=0.1)),
        ),
    )


@pytest.fixture
def lines(
    words,
    signatures,
    barcodes,
    formulas,
    selection_marks,
) -> tuple[Line, ...]:
    return (
        Line(
            order=0,
            content="line1",
            confidence=0.9,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            words=words,
            signatures=signatures,
            barcodes=barcodes,
            formulas=formulas,
            selection_marks=selection_marks,
        ),
        Line(
            order=1,
            content="line2",
            confidence=0.9,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            words=words,
            signatures=signatures,
            barcodes=barcodes,
            formulas=formulas,
            selection_marks=selection_marks,
        ),
        Line(
            order=2,
            content="line1",
            confidence=0.9,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            words=words,
            signatures=signatures,
            barcodes=barcodes,
            formulas=formulas,
            selection_marks=selection_marks,
        ),
        Line(
            order=3,
            content="line2",
            confidence=0.9,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            words=words,
            signatures=signatures,
            barcodes=barcodes,
            formulas=formulas,
            selection_marks=selection_marks,
        ),
    )


@pytest.fixture
def paragraphs(lines) -> tuple[Paragraph, ...]:
    return (
        Paragraph(
            id_=EntityId(),
            order=12,
            content="paragraph1",
            confidence=0.9,
            role="role",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            lines=lines,
        ),
        Paragraph(
            id_=EntityId(),
            order=13,
            content="paragraph2",
            confidence=0.9,
            role="role",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            lines=lines,
        ),
        Paragraph(
            id_=EntityId(),
            order=14,
            content="paragraph1",
            confidence=0.9,
            role="role",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            lines=lines,
        ),
        Paragraph(
            id_=EntityId(),
            order=15,
            content="paragraph2",
            confidence=0.9,
            role="role",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            lines=lines,
        ),
    )


@pytest.fixture
def kvp_elements_paragraphs(lines) -> tuple[Paragraph, ...]:
    return (
        Paragraph(
            id_=EntityId(),
            order=17,
            content="paragraph5",
            confidence=0.9,
            role="role",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            lines=lines,
        ),
        Paragraph(
            id_=EntityId(),
            order=19,
            content="paragraph2",
            confidence=0.9,
            role="role",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            lines=lines,
        ),
    )


@pytest.fixture
def cells_paragraphs(lines) -> tuple[Paragraph, ...]:
    return (
        Paragraph(
            id_=EntityId(),
            order=21,
            content="paragraph9",
            confidence=0.9,
            role="role",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            lines=lines,
        ),
        Paragraph(
            id_=EntityId(),
            order=22,
            content="paragraph20",
            confidence=0.9,
            role="role",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            lines=lines,
        ),
    )


@pytest.fixture
def cells() -> tuple[Cell, ...]:
    return (
        Cell(
            content="cell1",
            column_index=1,
            row_index=1,
            column_span=1,
            row_span=1,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            kind="kind",
        ),
        Cell(
            content="cell2",
            column_index=2,
            row_index=1,
            column_span=1,
            row_span=1,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            kind="kind",
        ),
        Cell(
            content="cell3",
            column_index=1,
            row_index=2,
            column_span=1,
            row_span=1,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            kind="kind",
        ),
        Cell(
            content="cell1",
            column_index=2,
            row_index=2,
            column_span=1,
            row_span=1,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            kind="kind",
        ),
    )


@pytest.fixture
def cells_with_paragraphs(cells_paragraphs) -> tuple[Cell, ...]:
    cells = []

    for column_index, paragraph in enumerate(cells_paragraphs):
        cells.append(
            Cell(
                content=paragraph.content,
                column_index=column_index,
                row_index=0,
                column_span=1,
                row_span=1,
                polygon=paragraph.polygon,
                kind="kind",
                paragraph_id=paragraph.id,
            )
        )

    return tuple(cells)


@pytest.fixture
def tables(cells, cells_with_paragraphs) -> tuple[Table, ...]:
    return (
        Table(
            id_=EntityId(),
            order=8,
            cells=cells,
            column_count=2,
            row_count=2,
            confidence=0.9,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        Table(
            id_=EntityId(),
            order=9,
            cells=cells,
            column_count=2,
            row_count=2,
            confidence=0.9,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        Table(
            id_=EntityId(),
            order=10,
            cells=cells,
            column_count=2,
            row_count=2,
            confidence=0.9,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
        Table(
            id_=EntityId(),
            order=11,
            cells=cells,
            column_count=2,
            row_count=2,
            confidence=0.9,
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
        ),
    )


@pytest.fixture
def table_with_paragraphs(cells_with_paragraphs) -> Table:
    return Table(
        id_=EntityId(),
        order=20,
        cells=cells_with_paragraphs,
        column_count=2,
        row_count=2,
        confidence=0.9,
        polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
    )


@pytest.fixture
def images(faker) -> tuple[Image, ...]:
    return (
        Image(
            id_=EntityId(),
            order=0,
            title="image1",
            file_path="1",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            description=faker.text(max_nb_chars=100),
        ),
        Image(
            id_=EntityId(),
            order=1,
            title="image2",
            file_path="2",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            description=faker.text(max_nb_chars=100),
        ),
        Image(
            id_=EntityId(),
            order=2,
            title="image3",
            file_path="3",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            description=faker.text(max_nb_chars=100),
        ),
        Image(
            id_=EntityId(),
            order=3,
            title="image4",
            file_path="4",
            polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1)),
            description=faker.text(max_nb_chars=100),
        ),
    )


@pytest.fixture
def key_value_pairs() -> tuple[KeyValuePair, ...]:
    return (
        KeyValuePair(
            id_=EntityId(),
            order=4,
            confidence=0.9,
            key=KeyValuePairElement(content="key1", polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))),
            value=KeyValuePairElement(content="value1", polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))),
        ),
        KeyValuePair(
            id_=EntityId(),
            order=5,
            confidence=0.9,
            key=KeyValuePairElement(content="key2", polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))),
            value=KeyValuePairElement(content="value2", polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))),
        ),
        KeyValuePair(
            id_=EntityId(),
            order=6,
            confidence=0.9,
            key=KeyValuePairElement(content="key3", polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))),
            value=KeyValuePairElement(content="value3", polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))),
        ),
        KeyValuePair(
            id_=EntityId(),
            order=7,
            confidence=0.9,
            key=KeyValuePairElement(content="key3", polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))),
            value=KeyValuePairElement(content="value3", polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))),
        ),
    )


@pytest.fixture
def key_value_pairs_with_paragraphs(kvp_elements_paragraphs) -> tuple[KeyValuePair, ...]:
    kvps = []

    for paragraph in kvp_elements_paragraphs:
        kvps.append(
            KeyValuePair(
                id_=EntityId(),
                order=paragraph.order - 1,
                confidence=0.9,
                key=KeyValuePairElement(content=uuid4().hex, polygon=(Point(x=0.2, y=0.0), Point(x=0.3, y=0.1))),
                value=KeyValuePairElement(
                    content=paragraph.content, polygon=paragraph.polygon, paragraph_id=paragraph.id
                ),
            )
        )

    return tuple(kvps)


@pytest.fixture
def transformations() -> Transformations:
    return Transformations(
        thresholding=Thresholding(low_value=1, high_value=2, flag=1),
        blurring=Blurring(kernel=(1, 2), sigma=1.0),
        grayscaling=True,
        orientation="orientation",
        angle=0.3,
    )


@pytest.fixture
def groups(
    images,
    key_value_pairs,
    paragraphs,
    tables,
) -> dict[Group, ...]:
    return {
        "Images": Group(id_=EntityId(), name="Images", members=frozenset(i.id for i in images)),
        "Tables": Group(id_=EntityId(), name="Tables", members=frozenset(i.id for i in tables)),
        "Paragraphs": Group(id_=EntityId(), name="Paragraphs", members=frozenset(i.id for i in paragraphs)),
        "Key Value Pairs": Group(
            id_=EntityId(), name="Key Value Pairs", members=frozenset(i.id for i in key_value_pairs)
        ),
    }


@pytest.fixture
def pages(
    first_page_id, second_page_id, transformations, images, key_value_pairs, paragraphs, tables, groups
) -> list[Page]:
    return [
        Page(
            id_=first_page_id,
            page_number=1,
            parsing_type=ParsingType.AZURE_FORM_RECOGNIZER,
            dimension=Dimension(width=10, height=10, unit="unit"),
            languages=(Language(language_code="eng", confidence=0.9), Language(language_code="eu", confidence=0.9)),
            file_path="path1.png",
            transformations=transformations,
            images=images,
            key_value_pairs=key_value_pairs,
            tables=tables,
            paragraphs=paragraphs,
            groups=tuple(groups.values()),
        ),
        Page(
            id_=second_page_id,
            page_number=2,
            parsing_type=ParsingType.AZURE_FORM_RECOGNIZER,
            dimension=Dimension(width=10, height=10, unit="unit"),
            languages=(Language(language_code="eng", confidence=0.9), Language(language_code="eu", confidence=0.9)),
            file_path="path1.png",
            transformations=transformations,
            images=images,
            key_value_pairs=key_value_pairs,
            tables=tables,
            paragraphs=paragraphs,
            groups=tuple(groups.values()),
        ),
    ]


@pytest.fixture
def page_without_optional_attributes(
    first_page_id,
    images,
    key_value_pairs,
    paragraphs,
    tables,
):
    return Page(
        id_=first_page_id,
        page_number=1,
        parsing_type=ParsingType.AZURE_FORM_RECOGNIZER,
        images=images,
        key_value_pairs=key_value_pairs,
        tables=tables,
        paragraphs=paragraphs,
    )


@pytest.fixture
def full_document_layout():
    return deepcopy(document_layout)


@pytest.fixture
def page_with_tables(pages):
    return pages[FIRST_ELEMENT]


@pytest.fixture
def page_without_tables(pages):
    page = deepcopy(pages[FIRST_ELEMENT])

    page._tables = []

    return page


@pytest.fixture
def page_with_images(pages):
    return deepcopy(pages[FIRST_ELEMENT])


@pytest.fixture
def raw_table_references():
    return [
        {
            "page_number": table.page_number,
            "table_id": table.table_id,
        }
        for table in merged_table.tables
    ]


@pytest.fixture
def raw_merged_table(raw_table_references):
    return {
        "parsing_type": merged_table.parsing_type,
        "tables": raw_table_references,
    }
