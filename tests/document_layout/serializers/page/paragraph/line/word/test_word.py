from deps_document_layout.serializers.document_layout import (
    SerializedPoint,
    SerializedStyle,
    SerializedWord,
)
from tests.document_layout.conftest import FIRST_ELEMENT


def test_from_model__success(words):
    word = words[FIRST_ELEMENT]

    result = SerializedWord.from_model(word)

    assert result.order == word.order
    assert result.content == word.content
    assert result.confidence == word.confidence

    assert isinstance(result.polygon, list)
    assert isinstance(result.polygon[FIRST_ELEMENT], SerializedPoint)
    assert len(result.polygon) == len(word.polygon)

    assert isinstance(result.style, SerializedStyle)


def test_to_dict__success(word_dict):
    result = SerializedWord(**word_dict).to_dict()

    assert result["order"] == word_dict["order"]
    assert result["content"] == word_dict["content"]
    assert result["confidence"] == word_dict["confidence"]
    assert isinstance(result["style"], dict)
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(word_dict["polygon"])
