from typing import Any

from pydantic import Field

from deps_document_layout.model.document_layout import Language

from ..configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedLanguage"]


class SerializedLanguage(ConfiguredBaseSerializer):
    language_code: str = Field(..., alias="languageCode")
    confidence: float

    @classmethod
    def from_model(cls, language: Language) -> "SerializedLanguage":
        return cls(
            language_code=language.language_code,
            confidence=language.confidence,
        )

    def to_model(self) -> Language:
        return Language(language_code=self.language_code, confidence=self.confidence)

    def to_dict(self) -> dict[str, Any]:
        return {"language_code": self.language_code, "confidence": self.confidence}
