import pytest

from deps_document_layout.model import KeyValuePairElementBuilder, Point


def test_key_value_pair_element_builder():
    content = "Test"
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))

    key_value_pair_element = KeyValuePairElementBuilder().with_content(content).with_polygon(polygon).build()

    assert key_value_pair_element.content == content
    assert key_value_pair_element.polygon == polygon

    order = 1
    confidence = 0.7
    role = "role"

    with pytest.raises(AttributeError):
        (
            KeyValuePairElementBuilder()
            .with_paragraph_content()
            .with_order(order)
            .with_content(content)
            .with_confidence(confidence)
            .with_role(role)
            .with_polygon(polygon)
            .build()
        )


def test_key_value_pair_element_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        KeyValuePairElementBuilder().with_page_id("test")
