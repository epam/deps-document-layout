from ...shared import Guard, ImmutableCheck, RangeCheck

__all__ = ["Language"]


class Language:
    language_code = Guard[str](str, ImmutableCheck())
    confidence = Guard[float](float, ImmutableCheck(), RangeCheck(min_value=0, max_value=1))

    def __init__(
        self,
        language_code: str,
        confidence: float,
    ) -> None:
        self.language_code = language_code
        self.confidence = confidence

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.language_code == other.language_code
            and self.confidence == other.confidence
        )

    def __repr__(self) -> str:
        return f"<class '{self.__class__.__name__}'>: {self.language_code = }, {self.confidence = }"

    def clone(self) -> "Language":
        return self.__class__(language_code=self.language_code, confidence=self.confidence)
