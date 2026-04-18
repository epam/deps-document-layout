from uuid import uuid4

from deps_document_layout.model import ParsingType
from deps_document_layout.serializers.document_layout import (
    SerializedLine,
    SerializedParagraph,
    SerializedPoint,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(paragraphs):
    paragraph = paragraphs[FIRST_ELEMENT]

    result = SerializedParagraph.from_model(paragraph)

    assert result.id == paragraph.id()
    assert result.order == paragraph.order
    assert result.content == paragraph.content
    assert result.confidence == paragraph.confidence
    assert result.role == paragraph.role
    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert len(result.polygon) == len(paragraph.polygon)
    assert isinstance(result.lines, list)
    assert isinstance(result.lines[FIRST_ELEMENT], SerializedLine)
    assert len(result.lines) == len(paragraph.lines)


def test_to_dict__without_optional__success(paragraph_dict):
    del paragraph_dict["confidence"]
    del paragraph_dict["role"]
    result = SerializedParagraph(**paragraph_dict).to_dict(
        page_id=uuid4().hex,
        parsing_type=ParsingType.TESSERACT,
    )

    assert result["confidence"] is None
    assert result["role"] is None


def test_to_dict__with_optional__success(paragraph_dict):
    page_id = uuid4().hex
    parsing_type = ParsingType.TESSERACT

    result = SerializedParagraph(**paragraph_dict).to_dict(page_id=page_id, parsing_type=parsing_type)

    assert result["id"] == paragraph_dict["id"]
    assert result["order"] == paragraph_dict["order"]
    assert result["content"] == paragraph_dict["content"]
    assert result["confidence"] == paragraph_dict["confidence"]
    assert result["role"] == paragraph_dict["role"]
    assert result["page_id"] == page_id
    assert result["parsing_type"] == parsing_type
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(paragraph_dict["polygon"])

    assert isinstance(result["lines"][FIRST_ELEMENT], dict)
    assert len(result["lines"]) == len(paragraph_dict["lines"])
