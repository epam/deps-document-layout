from copy import deepcopy

import pytest

from deps_document_layout.exceptions import ImageNotFoundError
from deps_document_layout.model import EntityId, Page

FIRST_ELEMENT: int = 0


def test_leave_requested_features__all_deleted(pages):
    page = deepcopy(pages[FIRST_ELEMENT])
    features = set()

    assert page.key_value_pairs
    assert page.paragraphs
    assert page.images
    assert page.tables

    page.leave_only(features)

    assert not page.key_value_pairs
    assert not page.paragraphs
    assert not page.images
    assert not page.tables


def test_find_paragraph_by_id(pages):
    page = pages[FIRST_ELEMENT]
    paragraph = page.paragraphs[-1]

    assert page.paragraph_of_id(paragraph.id) == paragraph
    assert page.paragraph_of_id(EntityId("test")) is None


def test_has_table(page_with_tables, page_without_tables):
    assert page_with_tables.has_table()
    assert not page_without_tables.has_table()


def test_getting_images_by_id(page_with_images: Page) -> None:
    image = page_with_images.images[-1]

    img_by_id = page_with_images.image_of_id(image.id())

    assert img_by_id is not None
    assert img_by_id.id() == image.id()
    assert img_by_id.title == image.title
    assert img_by_id.description == image.description
    assert img_by_id.polygon == image.polygon
    assert img_by_id.file_path == image.file_path

    assert page_with_images.image_of_id("non-existing-image-id") is None


def test_editing_image__non_existing_page__error(page_with_images: Page) -> None:
    with pytest.raises(ImageNotFoundError):
        page_with_images.update_image(
            image_id=EntityId("non-existing-image-id"),
            title="New Title",
        )


def test_editing_image__existing_image(page_with_images: Page) -> None:
    image = page_with_images.images[-1]
    new_title = "New Title"
    new_description = "New Description"
    new_polygon = ({"x": 0.1, "y": 0.1}, {"x": 0.2, "y": 0.2})
    new_file_path = "new_file_path.png"

    page_with_images.update_image(
        image_id=image.id,
        title=new_title,
        description=new_description,
        polygon=new_polygon,  # type: ignore
        file_path=new_file_path,
    )

    updated_image = page_with_images.image_of_id(image.id())

    assert updated_image.title == new_title
    assert updated_image.description == new_description
    assert updated_image.file_path == new_file_path

    for point in updated_image.polygon:
        assert {"x": point.x, "y": point.y} in new_polygon


def test_editing_image__existing_image__only_title_description(page_with_images: Page) -> None:
    image = page_with_images.images[-1]
    new_title = "New Title"
    new_description = "New Description"

    page_with_images.update_image(
        image_id=image.id,
        title=new_title,
        description=new_description,
    )

    updated_image = page_with_images.image_of_id(image.id())

    assert updated_image.title == new_title
    assert updated_image.description == new_description
