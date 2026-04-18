from uuid import uuid4

import pytest

from deps_document_layout.model import PageBuilder, ParsingType


@pytest.fixture
def page_builder():
    return (
        PageBuilder()
        .with_page_number(1)
        .with_parsing_type(ParsingType.AWS_TEXTRACT)
        .with_file_path("document_layout.pdf")
        .with_dimension(13, 37, "🍌")
        .with_language("EN", 0.99)
    )


@pytest.fixture
def group_name():
    return uuid4().hex


@pytest.fixture
def group_name2():
    return uuid4().hex


@pytest.fixture
def half_split_images(images):
    return images[: len(images) // 2], images[len(images) // 2 :]
