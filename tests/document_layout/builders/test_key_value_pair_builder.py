from deps_document_layout.model import KeyValuePairBuilder, KeyValuePairElement, Point


def test_key_value_pair_builder():
    order = 9
    confidence = 0.8

    key_polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))
    key_content = "key"

    value_polygon = (Point(x=0.1, y=0.0), Point(x=0.5, y=0.8))
    value_content = "value"

    key_value_pair = (
        KeyValuePairBuilder()
        .with_order(order)
        .with_confidence(confidence)
        .with_key()
        .with_content(key_content)
        .with_polygon(key_polygon)
        .with_value()
        .with_content(value_content)
        .with_polygon(value_polygon)
        .build()
    )

    assert key_value_pair.order == order
    assert key_value_pair.confidence == confidence
    assert key_value_pair.key == KeyValuePairElement(content=key_content, polygon=key_polygon)
    assert key_value_pair.value == KeyValuePairElement(content=value_content, polygon=value_polygon)
