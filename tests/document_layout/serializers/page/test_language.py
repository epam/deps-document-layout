from deps_document_layout.model.document_layout import Language
from deps_document_layout.serializers.document_layout import SerializedLanguage


def test_from_model__success():
    language = Language(language_code="eng", confidence=0.9)

    result = SerializedLanguage.from_model(language)

    assert result.language_code == language.language_code
    assert result.confidence == language.confidence
    assert result.dict(by_alias=True) == {"confidence": 0.9, "languageCode": "eng"}


def test_to_dict__success(language_dict):
    result = SerializedLanguage(**language_dict).to_dict()

    assert result["language_code"] == language_dict["languageCode"]
    assert result["confidence"] == language_dict["confidence"]
