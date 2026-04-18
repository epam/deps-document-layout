from deps_document_layout.serializers.document_layout import (
    SerializedDimension,
    SerializedImage,
    SerializedKeyValuePair,
    SerializedLanguage,
    SerializedPage,
    SerializedParagraph,
    SerializedTable,
    SerializedTransformations,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(pages):
    page = pages[0]

    result = SerializedPage.from_model(page)

    assert result.id == page.id()
    assert result.page_number == page.page_number
    assert result.parsing_type == page.parsing_type
    assert isinstance(result.dimension, SerializedDimension)
    assert isinstance(result.languages, list)
    assert isinstance(result.languages[FIRST_ELEMENT], SerializedLanguage)
    assert len(result.languages) == len(page.languages)
    assert result.file_path == page.file_path
    assert isinstance(result.transformations, SerializedTransformations)

    assert isinstance(result.images, list)
    assert isinstance(result.images[FIRST_ELEMENT], SerializedImage)
    assert len(result.images) == len(page.images)

    assert isinstance(result.key_value_pairs, list)
    assert isinstance(result.key_value_pairs[FIRST_ELEMENT], SerializedKeyValuePair)
    assert len(result.key_value_pairs) == len(page.key_value_pairs)

    assert isinstance(result.tables, list)
    assert isinstance(result.tables[FIRST_ELEMENT], SerializedTable)
    assert len(result.tables) == len(page.tables)

    assert isinstance(result.paragraphs, list)
    assert isinstance(result.paragraphs[FIRST_ELEMENT], SerializedParagraph)
    assert len(result.paragraphs) == len(page.paragraphs)


def test_page_without_optional_attributes_from_model__success(page_without_optional_attributes):
    page = page_without_optional_attributes

    result = SerializedPage.from_model(page)

    assert result.id == page.id()
    assert result.page_number == page.page_number
    assert result.parsing_type == page.parsing_type
    assert result.dimension is None
    assert result.languages is None
    assert result.file_path is None
    assert result.transformations is None

    assert isinstance(result.images, list)
    assert isinstance(result.images[FIRST_ELEMENT], SerializedImage)
    assert len(result.images) == len(page.images)

    assert isinstance(result.key_value_pairs, list)
    assert isinstance(result.key_value_pairs[FIRST_ELEMENT], SerializedKeyValuePair)
    assert len(result.key_value_pairs) == len(page.key_value_pairs)

    assert isinstance(result.tables, list)
    assert isinstance(result.tables[FIRST_ELEMENT], SerializedTable)
    assert len(result.tables) == len(page.tables)

    assert isinstance(result.paragraphs, list)
    assert isinstance(result.paragraphs[FIRST_ELEMENT], SerializedParagraph)
    assert len(result.paragraphs) == len(page.paragraphs)
