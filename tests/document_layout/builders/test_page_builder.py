import pytest

from deps_document_layout.model import Dimension, Language, PageBuilder, ParsingType


def get_paragraph_by_id(paragraph_id, paragraphs):
    for paragraph in paragraphs:
        if paragraph.id == paragraph_id:
            return paragraph


def build_paragraph(parent_builder, paragraph):
    parent_builder = (
        parent_builder.with_id(paragraph.id())
        .with_content(paragraph.content)
        .with_confidence(paragraph.confidence)
        .with_role(paragraph.role)
        .with_polygon(paragraph.polygon)
    )

    for line in paragraph.lines:
        parent_builder = (
            parent_builder.with_line()
            .with_content(line.content)
            .with_confidence(line.confidence)
            .with_polygon(line.polygon)
        )

        for word in line.words:
            parent_builder = (
                parent_builder.with_word()
                .with_content(word.content)
                .with_confidence(word.confidence)
                .with_polygon(word.polygon)
                .with_style(
                    background_color=word.style.background_color,
                    color=word.style.color,
                    bold=word.style.bold,
                    italic=word.style.italic,
                    handwritten=word.style.handwritten,
                    font_type=word.style.font_type,
                    font_size=word.style.font_size,
                    underlined=word.style.underlined,
                    strikeout=word.style.strikeout,
                    subscript=word.style.subscript,
                    superscript=word.style.superscript,
                    smallcaps=word.style.smallcaps,
                )
            )

        for selection_mark in line.selection_marks:
            parent_builder = (
                parent_builder.with_selection_mark()
                .with_state(selection_mark.state)
                .with_confidence(selection_mark.confidence)
                .with_polygon(selection_mark.polygon)
            )

        for barcode in line.barcodes:
            parent_builder = (
                parent_builder.with_barcode()
                .with_value(barcode.value)
                .with_kind(barcode.kind)
                .with_confidence(barcode.confidence)
                .with_polygon(barcode.polygon)
            )

        for formula in line.formulas:
            parent_builder = (
                parent_builder.with_formula()
                .with_value(formula.value)
                .with_kind(formula.kind)
                .with_confidence(formula.confidence)
                .with_polygon(formula.polygon)
            )

        for signature in line.signatures:
            parent_builder = (
                parent_builder.with_signature()
                .with_value(signature.value)
                .with_confidence(signature.confidence)
                .with_polygon(signature.polygon)
            )

    return parent_builder


def build_table(parent_builder, table, paragraphs):
    parent_builder = (
        parent_builder.with_id(table.id())
        .with_confidence(table.confidence)
        .with_column_count(table.column_count)
        .with_row_count(table.row_count)
        .with_polygon(table.polygon)
    )

    for cell in table.cells:
        parent_builder = (
            parent_builder.with_cell()
            .with_column_index(cell.column_index)
            .with_column_span(cell.column_span)
            .with_row_index(cell.row_index)
            .with_row_span(cell.row_span)
            .with_kind(cell.kind)
        )

        if cell.paragraph_id is not None:
            paragraph = get_paragraph_by_id(cell.paragraph_id, paragraphs)
            parent_builder = build_paragraph(parent_builder.with_paragraph_content(), paragraph)

        else:
            parent_builder = parent_builder.with_content(cell.content).with_polygon(cell.polygon)

    return parent_builder


def build_key_value_pair(parent_builder, key_value_pair, paragraphs):
    parent_builder = parent_builder.with_id(key_value_pair.id()).with_confidence(key_value_pair.confidence).with_key()

    if key_value_pair.key.paragraph_id is not None:
        paragraph = get_paragraph_by_id(key_value_pair.key.paragraph_id, paragraphs)
        parent_builder = build_paragraph(parent_builder.with_paragraph_content(), paragraph)

    else:
        parent_builder = parent_builder.with_content(key_value_pair.key.content).with_polygon(
            key_value_pair.key.polygon
        )

    parent_builder = parent_builder.with_value()

    if key_value_pair.value.paragraph_id is not None:
        paragraph = get_paragraph_by_id(key_value_pair.value.paragraph_id, paragraphs)
        parent_builder = build_paragraph(parent_builder.with_paragraph_content(), paragraph)

    else:
        parent_builder = parent_builder.with_content(key_value_pair.value.content).with_polygon(
            key_value_pair.value.polygon
        )

    return parent_builder


def build_image(parent_builder, image):
    return (
        parent_builder.with_id(image.id())
        .with_title(image.title)
        .with_file_path(image.file_path)
        .with_polygon(image.polygon)
        .with_description(image.description)
    )


def test_page_builder(
    first_page_id,
    transformations,
    images,
    paragraphs,
    key_value_pairs,
    tables,
    kvp_elements_paragraphs,
    key_value_pairs_with_paragraphs,
    cells_paragraphs,
    table_with_paragraphs,
):
    page_number = 1
    parsing_type = ParsingType.AWS_TEXTRACT
    dimension = Dimension(width=10, height=10, unit="unit")
    languages = (Language(language_code="eng", confidence=0.9), Language(language_code="eu", confidence=0.9))
    file_path = "path.png"

    page_builder = (
        PageBuilder()
        .with_id(first_page_id())
        .with_page_number(page_number)
        .with_parsing_type(parsing_type)
        .with_dimension(width=dimension.width, height=dimension.height, unit=dimension.unit)
        .with_file_path(file_path)
        .with_transformations()
        .with_thresholding(
            low_value=transformations.thresholding.low_value,
            high_value=transformations.thresholding.high_value,
            flag=transformations.thresholding.flag,
        )
        .with_blurring(kernel=transformations.blurring.kernel, sigma=transformations.blurring.sigma)
        .with_orientation(transformations.orientation)
        .with_angle(transformations.angle)
    )

    if transformations.grayscaling:
        page_builder = page_builder.with_grayscaling()

    for language in languages:
        page_builder = page_builder.with_language(language_code=language.language_code, confidence=language.confidence)

    for image in images:
        page_builder = build_image(page_builder.with_image(), image)

    for key_value_pair in key_value_pairs:
        page_builder = build_key_value_pair(page_builder.with_key_value_pair(), key_value_pair, paragraphs)

    for table in tables:
        page_builder = build_table(page_builder.with_table(), table, paragraphs)

    for paragraph in paragraphs:
        page_builder = build_paragraph(page_builder.with_paragraph(), paragraph)

    for key_value_pair in key_value_pairs_with_paragraphs:
        page_builder = build_key_value_pair(page_builder.with_key_value_pair(), key_value_pair, kvp_elements_paragraphs)

    page_builder = build_table(page_builder.with_table(), table_with_paragraphs, cells_paragraphs)

    page = page_builder.build()

    assert page.id == first_page_id
    assert page.page_number == page_number
    assert page.parsing_type == parsing_type
    assert page.dimension == dimension
    assert page.languages == languages
    assert page.file_path == file_path
    assert page.transformations == transformations
    assert page.images == images
    assert page.paragraphs == paragraphs + kvp_elements_paragraphs + cells_paragraphs
    assert page.tables == tables + (table_with_paragraphs,)
    assert page.key_value_pairs == key_value_pairs + key_value_pairs_with_paragraphs


def test_page_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        PageBuilder().with_page()
