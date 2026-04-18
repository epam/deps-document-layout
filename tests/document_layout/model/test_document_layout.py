from copy import deepcopy
from itertools import chain

import pytest

from deps_document_layout.exceptions import (
    DocumentLayoutClonePageError,
    PageNotFoundError,
)
from deps_document_layout.model import (
    DocumentLayout,
    EntityId,
    MergedTable,
    ParsingFeature,
    ParsingType,
    TableReference,
    TenantId,
)
from tests.data.document_layout import merged_table


def test_document_layout__add_page(pages):
    document_layout = DocumentLayout(id_=EntityId(), tenant_id=TenantId("tenant_id"))

    for page in pages:
        page_builder = (
            document_layout.add_page()
            .with_id(page.id())
            .with_page_number(page.page_number)
            .with_parsing_type(page.parsing_type)
            .with_dimension(width=page.dimension.width, height=page.dimension.height, unit=page.dimension.unit)
            .with_file_path(page.file_path)
            .with_transformations()
            .with_thresholding(
                low_value=page.transformations.thresholding.low_value,
                high_value=page.transformations.thresholding.high_value,
                flag=page.transformations.thresholding.flag,
            )
            .with_blurring(kernel=page.transformations.blurring.kernel, sigma=page.transformations.blurring.sigma)
            .with_orientation(page.transformations.orientation)
            .with_angle(page.transformations.angle)
        )

        if page.transformations.grayscaling:
            page_builder = page_builder.with_grayscaling()

        for language in page.languages:
            page_builder = page_builder.with_language(
                language_code=language.language_code, confidence=language.confidence
            )

        for image in page.images:
            page_builder = (
                page_builder.with_image()
                .with_id(image.id())
                .with_title(image.title)
                .with_file_path(image.file_path)
                .with_polygon(image.polygon)
                .with_description(image.description)
            )

        for key_value_pair in page.key_value_pairs:
            page_builder = (
                page_builder.with_key_value_pair()
                .with_id(key_value_pair.id())
                .with_confidence(key_value_pair.confidence)
                .with_key()
                .with_content(key_value_pair.key.content)
                .with_polygon(key_value_pair.key.polygon)
                .with_value()
                .with_content(key_value_pair.value.content)
                .with_polygon(key_value_pair.value.polygon)
            )

        for table in page.tables:
            page_builder = (
                page_builder.with_table()
                .with_id(table.id())
                .with_confidence(table.confidence)
                .with_column_count(table.column_count)
                .with_row_count(table.row_count)
                .with_polygon(table.polygon)
            )

            for cell in table.cells:
                page_builder = (
                    page_builder.with_cell()
                    .with_content(cell.content)
                    .with_column_index(cell.column_index)
                    .with_column_span(cell.column_span)
                    .with_row_index(cell.row_index)
                    .with_row_span(cell.row_span)
                    .with_polygon(cell.polygon)
                    .with_kind(cell.kind)
                )

        for paragraph in page.paragraphs:
            page_builder = (
                page_builder.with_paragraph()
                .with_id(paragraph.id())
                .with_content(paragraph.content)
                .with_confidence(paragraph.confidence)
                .with_role(paragraph.role)
                .with_polygon(paragraph.polygon)
            )

            for line in paragraph.lines:
                page_builder = (
                    page_builder.with_line()
                    .with_content(line.content)
                    .with_confidence(line.confidence)
                    .with_polygon(line.polygon)
                )

                for word in line.words:
                    page_builder = (
                        page_builder.with_word()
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
                    page_builder = (
                        page_builder.with_selection_mark()
                        .with_state(selection_mark.state)
                        .with_confidence(selection_mark.confidence)
                        .with_polygon(selection_mark.polygon)
                    )

                for barcode in line.barcodes:
                    page_builder = (
                        page_builder.with_barcode()
                        .with_value(barcode.value)
                        .with_kind(barcode.kind)
                        .with_confidence(barcode.confidence)
                        .with_polygon(barcode.polygon)
                    )

                for formula in line.formulas:
                    page_builder = (
                        page_builder.with_formula()
                        .with_value(formula.value)
                        .with_kind(formula.kind)
                        .with_confidence(formula.confidence)
                        .with_polygon(formula.polygon)
                    )

                for signature in line.signatures:
                    page_builder = (
                        page_builder.with_signature()
                        .with_value(signature.value)
                        .with_confidence(signature.confidence)
                        .with_polygon(signature.polygon)
                    )

        page_builder.build()

    assert len(document_layout.pages) == len(pages)
    assert document_layout.parsing_features == {}

    for document_layout_page, page in zip(document_layout.pages, pages):
        assert page.id == document_layout_page.id
        assert page.page_number == document_layout_page.page_number
        assert page.parsing_type == document_layout_page.parsing_type
        assert page.dimension == document_layout_page.dimension
        assert page.languages == document_layout_page.languages
        assert page.file_path == document_layout_page.file_path
        assert page.transformations == document_layout_page.transformations
        assert page.images == document_layout_page.images
        assert page.paragraphs == document_layout_page.paragraphs
        assert page.tables == document_layout_page.tables
        assert page.key_value_pairs == document_layout_page.key_value_pairs


def test_update_parsing_features__empty_features__added(document_layout):
    parsing_type = ParsingType.AZURE_FORM_RECOGNIZER
    features = {ParsingFeature.IMAGES, ParsingFeature.TABLES}
    expected_result = {parsing_type: features}

    document_layout.update_parsing_features(parsing_type, features)

    assert document_layout.parsing_features == expected_result


def test_update_parsing_features__features_exist__updated(document_layout):
    parsing_type = ParsingType.AZURE_FORM_RECOGNIZER
    features = {ParsingFeature.IMAGES, ParsingFeature.TABLES}
    additional_features = {ParsingFeature.KEY_VALUE_PAIRS}
    document_layout.update_parsing_features(parsing_type, features)

    document_layout.update_parsing_features(parsing_type, additional_features)

    expected_result = {parsing_type: features | additional_features}

    assert document_layout.parsing_features == expected_result


def test_leave_requested_features__document_layout_without_pages__no_error(document_layout):
    features = {ParsingFeature.IMAGES, ParsingFeature.TABLES}
    document_layout.leave_only(features)


def test_leave_requested_features__kvp_text__deleted(full_document_layout):
    features = {ParsingFeature.IMAGES, ParsingFeature.TABLES}
    for page in full_document_layout:
        assert page.key_value_pairs
        assert page.paragraphs
        assert page.images
        assert page.tables

    full_document_layout.leave_only(features)

    for page in full_document_layout:
        assert not page.key_value_pairs
        assert not page.paragraphs
        assert page.images
        assert page.tables


def test_has_features__empty_features__no_error(document_layout):
    parsing_type = ParsingType.AZURE_FORM_RECOGNIZER
    features = {ParsingFeature.IMAGES, ParsingFeature.TABLES}

    result = document_layout.has_features(parsing_type, features)

    assert result is False


def test_has_features__features_exist__parsing_needed__true(document_layout):
    parsing_type = ParsingType.AZURE_FORM_RECOGNIZER
    features = {ParsingFeature.IMAGES, ParsingFeature.TABLES}
    document_layout.update_parsing_features(ParsingType.AZURE_FORM_RECOGNIZER, features)

    result = document_layout.has_features(parsing_type, features)

    assert result is True


def test_has_features__features_exist__parsing_not_needed__false(document_layout):
    parsing_type = ParsingType.AZURE_FORM_RECOGNIZER
    features = {ParsingFeature.IMAGES, ParsingFeature.TABLES}
    needed_features = {ParsingFeature.KEY_VALUE_PAIRS}
    document_layout.update_parsing_features(parsing_type, features)

    result = document_layout.has_features(parsing_type, needed_features)

    assert result is False


def test_has_features__features_exist__another_parsing_type__false(document_layout):
    parsing_type = ParsingType.AZURE_FORM_RECOGNIZER
    features = {ParsingFeature.IMAGES, ParsingFeature.TABLES}
    document_layout.update_parsing_features(parsing_type, features)
    needed_parsing_type = ParsingType.AWS_TEXTRACT

    result = document_layout.has_features(needed_parsing_type, features)

    assert result is False


def test_has_features__features_exist__empty_needed_features__true(document_layout):
    parsing_type = ParsingType.AZURE_FORM_RECOGNIZER
    features = {ParsingFeature.IMAGES, ParsingFeature.TABLES}
    needed_features = set()
    document_layout.update_parsing_features(parsing_type, features)

    result = document_layout.has_features(parsing_type, needed_features)

    assert result is True


def test_has_features__empty_features__empty_needed_features__true(document_layout):
    parsing_type = ParsingType.AZURE_FORM_RECOGNIZER
    features = set()
    needed_features = set()
    document_layout.update_parsing_features(parsing_type, features)

    result = document_layout.has_features(parsing_type, needed_features)

    assert result is True


def test_clear__cleared(full_document_layout):
    assert full_document_layout.pages

    full_document_layout.clear()

    assert not full_document_layout.pages


def test_clear_merged_tables__cleared(full_document_layout):
    assert full_document_layout.merged_tables

    full_document_layout.clear_merged_tables()

    assert not full_document_layout.merged_tables


def test_clear_merged_tables__by_parsing_type__cleared(full_document_layout):
    assert full_document_layout.merged_tables

    parsing_types = list(full_document_layout.merged_tables.keys())

    for parsing_type in parsing_types:
        full_document_layout.clear_merged_tables(parsing_type=parsing_type)

    assert not full_document_layout.merged_tables


def test_find_paragraph_by_id(full_document_layout):
    paragraph = full_document_layout.pages[-1].paragraphs[-1]

    assert full_document_layout.paragraph_of_id(paragraph.id) == paragraph
    assert full_document_layout.paragraph_of_id(EntityId("test")) is None


def test_register_merged_table__existing_tables__registered(full_document_layout, raw_merged_table):
    full_document_layout._merged_tables.clear()

    full_document_layout.register_merged_tables(raw_merged_table)

    assert full_document_layout.merged_tables == {ParsingType.AWS_TEXTRACT: [merged_table]}


def test_register_merged_table__reregistering__no_error(full_document_layout, raw_merged_table):
    full_document_layout._merged_tables = {ParsingType.AWS_TEXTRACT: []}

    full_document_layout.register_merged_tables(raw_merged_table)
    full_document_layout.register_merged_tables(raw_merged_table)
    full_document_layout.register_merged_tables(raw_merged_table)

    assert full_document_layout.merged_tables == {ParsingType.AWS_TEXTRACT: [merged_table]}


def test_register_merged_table__non_existing_pages__error(document_layout, raw_merged_table):
    with pytest.raises(RuntimeError):
        document_layout.register_merged_tables(raw_merged_table)


def test_register_merged_table__non_existing_table__error(full_document_layout, raw_merged_table):
    raw_merged_table["tables"][0]["table_id"] = "non-existing-table-id"
    with pytest.raises(RuntimeError):
        full_document_layout.register_merged_tables(raw_merged_table)


def test_register_merged_table__non_valid_parsing_type__error(full_document_layout, raw_merged_table):
    raw_merged_table["parsing_type"] = ParsingType.TESSERACT
    with pytest.raises(RuntimeError):
        full_document_layout.register_merged_tables(raw_merged_table)


def test_register_merged_table__tables_sorted(full_document_layout):
    raw_merged_table = {
        "parsing_type": ParsingType.AWS_TEXTRACT,
        "tables": [
            {"table_id": "table-2", "page_number": 3},
            {"table_id": "table-1", "page_number": 2},
            {"table_id": "table-0", "page_number": 1},
            {"table_id": "table-3", "page_number": 4},
        ],
    }

    created_merged_table = MergedTable(
        parsing_type=raw_merged_table["parsing_type"],
        tables=[TableReference.from_raw(raw_table) for raw_table in raw_merged_table["tables"]],
    )

    for idx, table_ref in enumerate(created_merged_table.tables):
        assert table_ref.table_id == f"table-{idx}"


def test_clone__cloned(full_document_layout):
    original_document_layout = deepcopy(full_document_layout)
    original_parsing_type = list(full_document_layout.parsing_features)[0]
    new_parsing_type = ParsingType.USER_DEFINED

    full_document_layout.clone_pages_with_new_parsing_type(
        original_parsing_type=original_parsing_type, new_parsing_type=new_parsing_type
    )

    paragraph_ids_map = {}
    assert (
        full_document_layout.parsing_features[ParsingType.USER_DEFINED]
        == original_document_layout.parsing_features[original_parsing_type]
    )
    assert len(full_document_layout.pages) == len(original_document_layout.pages)

    for new_page, original_page in zip(full_document_layout.pages, original_document_layout.pages):
        assert new_page.page_number == original_page.page_number
        assert new_page.parsing_type != original_page.parsing_type
        assert new_page.dimension == original_page.dimension
        assert new_page.languages == original_page.languages
        assert new_page.file_path == original_page.file_path
        assert new_page.transformations == original_page.transformations

        assert len(new_page.images) == len(original_page.images)
        for new_image, original_image in zip(new_page.images, original_page.images):
            assert new_image.order == original_image.order
            assert new_image.file_path == original_image.file_path
            assert new_image.title == original_image.title
            assert new_image.polygon == original_image.polygon
            assert new_image.description == original_image.description

        assert len(new_page.paragraphs) == len(original_page.paragraphs)
        for new_paragraph, original_paragraph in zip(new_page.paragraphs, original_page.paragraphs):
            assert new_paragraph.order == original_paragraph.order
            assert new_paragraph.content == original_paragraph.content
            assert new_paragraph.polygon == original_paragraph.polygon
            assert new_paragraph.confidence == original_paragraph.confidence
            assert new_paragraph.role == original_paragraph.role

            paragraph_ids_map[new_paragraph.id] = original_paragraph.id

            assert len(new_paragraph.lines) == len(original_paragraph.lines)
            for new_line, original_line in zip(new_paragraph.lines, original_paragraph.lines):
                assert new_line == original_line

        assert len(new_page.tables) == len(original_page.tables)
        for new_table, original_table in zip(new_page.tables, original_page.tables):
            assert new_table.order == original_table.order
            assert new_table.column_count == original_table.column_count
            assert new_table.row_count == original_table.row_count
            assert new_table.polygon == original_table.polygon
            assert new_table.confidence == original_table.confidence

            assert len(new_table.cells) == len(original_table.cells)
            for new_cell, original_cell in zip(new_table.cells, original_table.cells):
                assert new_cell.content == original_cell.content
                assert new_cell.column_index == original_cell.column_index
                assert new_cell.column_span == original_cell.column_span
                assert new_cell.row_index == original_cell.row_index
                assert new_cell.row_span == original_cell.row_span
                assert new_cell.polygon == original_cell.polygon
                assert new_cell.kind == original_cell.kind
                assert paragraph_ids_map.get(new_cell.paragraph_id) == original_cell.paragraph_id

        assert len(new_page.key_value_pairs) == len(original_page.key_value_pairs)
        for new_kv_pair, original_kv_pair in zip(new_page.key_value_pairs, original_page.key_value_pairs):
            assert new_kv_pair.order == original_kv_pair.order
            assert new_kv_pair.key.content == original_kv_pair.key.content
            assert new_kv_pair.key.polygon == original_kv_pair.key.polygon
            assert paragraph_ids_map.get(new_kv_pair.key.paragraph_id) == original_kv_pair.key.paragraph_id

            assert new_kv_pair.confidence == original_kv_pair.confidence
            if new_kv_pair.value or original_kv_pair.value:
                assert new_kv_pair.value.content == original_kv_pair.value.content
                assert new_kv_pair.value.polygon == original_kv_pair.value.polygon
                assert paragraph_ids_map.get(new_kv_pair.value.paragraph_id) == original_kv_pair.value.paragraph_id

        assert len(new_page.groups) == len(original_page.groups)
        for new_group, original_group in zip(new_page.groups, original_page.groups):
            assert new_group.name == original_group.name

            assert len(new_group.members) == len(original_group.members)
            for new_member, original_member in zip(new_group.members, original_group.members):
                new_elem = next(filter(lambda elem: elem.id == new_member, new_page.get_elements()))
                original_elem = next(filter(lambda elem: elem.id == original_member, original_page.get_elements()))
                assert new_elem.order == original_elem.order

    assert len(full_document_layout.merged_tables) == len(
        original_document_layout.merged_tables,
    )
    for new_merged_table, original_merged_table in zip(
        list(
            chain.from_iterable(
                merged_table.tables
                for merged_table_list in full_document_layout.merged_tables.values()
                for merged_table in merged_table_list
            )
        ),
        list(
            chain.from_iterable(
                merged_table.tables
                for merged_table_list in original_document_layout.merged_tables.values()
                for merged_table in merged_table_list
            )
        ),
    ):
        new_tables = [table for page in full_document_layout.pages for table in page.tables]
        for page in full_document_layout.pages:
            for table in page.tables:
                new_tables.append(table)

        new_page_number_for_elem = None
        for page in full_document_layout.pages:
            for table in page.tables:
                if table.id() == new_merged_table.table_id:
                    new_page_number_for_elem = page.page_number

        original_page_number_for_elem = None
        for page in original_document_layout.pages:
            for table in page.tables:
                if table.id() == original_merged_table.table_id:
                    original_page_number_for_elem = page.page_number

        assert new_page_number_for_elem == original_page_number_for_elem


def test_clone__document_layout_doesnt_have__parsing_type__error(full_document_layout):
    with pytest.raises(DocumentLayoutClonePageError):
        full_document_layout.clone_pages_with_new_parsing_type(
            original_parsing_type=ParsingType.CUSTOM, new_parsing_type=ParsingType.USER_DEFINED
        )


def test_clone__document_layout_already_has__parsing_type__error(full_document_layout):
    with pytest.raises(DocumentLayoutClonePageError):
        full_document_layout.clone_pages_with_new_parsing_type(
            original_parsing_type=ParsingType.AWS_TEXTRACT, new_parsing_type=ParsingType.AWS_TEXTRACT
        )


def test_clone__document_layout_without_pages__error(document_layout):
    with pytest.raises(DocumentLayoutClonePageError):
        document_layout.clone_pages_with_new_parsing_type(
            original_parsing_type=ParsingType.AWS_TEXTRACT, new_parsing_type=ParsingType.AWS_TEXTRACT
        )


def test_editing_image__non_existing_page__error(full_document_layout: DocumentLayout) -> None:
    with pytest.raises(PageNotFoundError):
        full_document_layout.update_image(
            page_id=EntityId("non-existing-page-id"),
            image_id=EntityId("non-existing-image-id"),
            title="New Title",
        )


def test_retain_merged_tables_only_for__ok(full_document_layout: DocumentLayout) -> None:
    full_document_layout.retain_merged_tables_only_for(ParsingType.TESSERACT)

    assert not full_document_layout.merged_tables
