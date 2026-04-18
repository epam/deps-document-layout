from deps_document_layout.serializers.document_layout import SerializedDocumentLayout
from tests.data.document_layout import document_layout, document_layout_dict, tenant_id

FIRST_ELEMENT: int = 0


def test_from_model__no_error():
    result = SerializedDocumentLayout.from_model(document_layout).dict(by_alias=True)

    assert document_layout_dict["documentLayoutId"] == result["documentLayoutId"]
    assert document_layout_dict["mergedTables"] == result["mergedTables"]
    assert document_layout_dict["pages"] == result["pages"]
    assert document_layout_dict["parsingFeatures"].keys() == result["parsingFeatures"].keys()
    for value1, value2 in zip(
        document_layout_dict["parsingFeatures"].values(),
        result["parsingFeatures"].values(),
    ):
        for feature in value1:
            assert feature in value2


def test_to_dict__document_layout__no_error():
    result = SerializedDocumentLayout(**document_layout_dict).to_dict(tenant_id)
    assert result["document_layout"]["id"] == document_layout_dict["documentLayoutId"]
    assert result["document_layout"]["parsing_features"] == document_layout_dict["parsingFeatures"]
    assert result["document_layout"]["tenant_id"] == tenant_id
    assert result["pages"]
    assert result["document_layout"]["merged_tables"]


def test_to_dict__page__no_error():
    layout = SerializedDocumentLayout(**document_layout_dict).to_dict(tenant_id)

    result_page = layout["pages"]["pages"][FIRST_ELEMENT]
    orig_page = document_layout_dict["pages"][FIRST_ELEMENT]

    assert result_page["dimension"] == orig_page["dimension"]
    assert result_page["document_layout_id"] == document_layout_dict["documentLayoutId"]
    assert result_page["file_path"] == orig_page["filePath"]
    assert result_page["groups"] == orig_page["groups"]
    assert result_page["id"] == orig_page["id"]
    assert result_page["page_number"] == orig_page["pageNumber"]
    assert result_page["parsing_type"] == orig_page["parsingType"]
    assert result_page["languages"]
    assert result_page["transformations"]


def test_to_model__valid_model():
    obtained_layout = SerializedDocumentLayout.from_model(document_layout).to_model(tenant_id=tenant_id)
    assert obtained_layout == document_layout
    for attribute in ("tenant_id", "parsing_features", "pages"):
        assert getattr(obtained_layout, attribute) == getattr(
            document_layout, attribute
        ), f"{attribute} attributes differs"
    assert len(obtained_layout.pages) == len(document_layout.pages)
    for page, sample_page in zip(obtained_layout.pages, document_layout.pages):
        for attribute in (
            "id",
            "page_number",
            "parsing_type",
            "dimension",
            "languages",
            "file_path",
            "transformations",
            "images",
            "paragraphs",
            "tables",
            "key_value_pairs",
        ):
            assert getattr(page, attribute) == getattr(sample_page, attribute), f"{attribute} attributes differs"
