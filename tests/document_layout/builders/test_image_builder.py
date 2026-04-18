import pytest

from deps_document_layout.model import ImageBuilder, Point


def test_image_builder():
    order = 0
    title = "Test"
    file_path = "0.png"
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))

    image = ImageBuilder().with_order(order).with_title(title).with_file_path(file_path).with_polygon(polygon).build()

    assert image.order == order
    assert image.title == title
    assert image.file_path == file_path
    assert image.polygon == polygon


def test_image_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        ImageBuilder().with_image()


def test_image_builder__without_title__built():
    order = 0
    file_path = "0.png"
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))

    image = ImageBuilder().with_order(order).with_file_path(file_path).with_polygon(polygon).build()

    assert image


def test_image_builder__with_description__built(faker):
    order = 0
    file_path = "0.png"
    polygon = (Point(x=0.0, y=0.0), Point(x=0.9, y=0.8))
    description = faker.text(max_nb_chars=100)

    image = (
        ImageBuilder()
        .with_order(order)
        .with_file_path(file_path)
        .with_polygon(polygon)
        .with_description(description)
        .build()
    )

    assert image.description == description
