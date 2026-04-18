from copy import deepcopy
from typing import Any

import pytest

from tests.data.document_layout import document_layout_dict as layout_dict
from tests.document_layout.conftest import FIRST_ELEMENT


@pytest.fixture
def document_layout_dict() -> dict[str, Any]:
    return deepcopy(layout_dict)


@pytest.fixture
def document_layout_id(document_layout_dict) -> str:
    return document_layout_dict["documentLayoutId"]


@pytest.fixture
def page_dict(document_layout_dict) -> dict[str, Any]:
    return document_layout_dict["pages"][FIRST_ELEMENT]


@pytest.fixture
def image_dict(page_dict) -> dict[str, Any]:
    return page_dict["images"][FIRST_ELEMENT]


@pytest.fixture
def language_dict(page_dict) -> dict[str, Any]:
    return page_dict["languages"][FIRST_ELEMENT]


@pytest.fixture
def key_value_pair_dict(page_dict) -> dict[str, Any]:
    return page_dict["keyValuePairs"][FIRST_ELEMENT]


@pytest.fixture
def key_value_pair_element_dict(key_value_pair_dict) -> dict[str, Any]:
    return key_value_pair_dict["key"]


@pytest.fixture
def paragraph_dict(page_dict) -> dict[str, Any]:
    return page_dict["paragraphs"][FIRST_ELEMENT]


@pytest.fixture
def line_dict(paragraph_dict) -> dict[str, Any]:
    return paragraph_dict["lines"][FIRST_ELEMENT]


@pytest.fixture
def barcode_dict(line_dict) -> dict[str, Any]:
    return line_dict["barcodes"][FIRST_ELEMENT]


@pytest.fixture
def formula_dict(line_dict) -> dict[str, Any]:
    return line_dict["formulas"][FIRST_ELEMENT]


@pytest.fixture
def selection_mark_dict(line_dict) -> dict[str, Any]:
    return line_dict["selectionMarks"][FIRST_ELEMENT]


@pytest.fixture
def signature_dict(line_dict) -> dict[str, Any]:
    return line_dict["signatures"][FIRST_ELEMENT]


@pytest.fixture
def word_dict(line_dict) -> dict[str, Any]:
    return line_dict["words"][FIRST_ELEMENT]


@pytest.fixture
def style_dict(word_dict) -> dict[str, Any]:
    return word_dict["style"]


@pytest.fixture
def table_dict(page_dict) -> dict[str, Any]:
    return page_dict["tables"][FIRST_ELEMENT]


@pytest.fixture
def cell_dict(table_dict) -> dict[str, Any]:
    return table_dict["cells"][FIRST_ELEMENT]


@pytest.fixture
def transformations_dict(page_dict) -> dict[str, Any]:
    return page_dict["transformations"]
