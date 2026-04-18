import pytest

from deps_document_layout.model import FormatCheck, Guard, IllegalArgumentError


def test_validator_default_checks_none():
    expected_message = "Attribute test_attr for object object should be provided."

    validator = Guard(int)
    validator.__set_name__(object(), "test_attr")

    with pytest.raises(IllegalArgumentError) as exc_info:
        validator.validate(object(), None)

        assert str(exc_info.value) == expected_message


def test_validator_default_checks_type():
    expected_message = "Attribute test_attr for object object should be int."

    validator = Guard(int)
    validator.__set_name__(object(), "test_attr")

    with pytest.raises(IllegalArgumentError) as exc_info:
        validator.validate(object(), "1")

        assert str(exc_info.value) == expected_message


def test_validator_additional_check():
    expected_message = "Attribute test_attr for object object should not contain special symbols."

    validator = Guard(str, FormatCheck(r"[\w]*"))
    validator.__set_name__(object(), "test_attr")

    with pytest.raises(IllegalArgumentError) as exc_info:
        validator.validate(object(), "1/")

        assert str(exc_info.value) == expected_message
