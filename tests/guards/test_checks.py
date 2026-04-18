from typing import TypeVar, Union

import pytest

from deps_document_layout.model import (
    AttributeName,
    FormatCheck,
    FrameImmutableCheck,
    IllegalArgumentError,
    ImmutableCheck,
    NoneCheck,
    RangeCheck,
    TypeCheck,
)

T = TypeVar("T", str, bool)
INT: int = 123


def test_none_check():
    expected_message = "Attribute test_name for object object should be provided."

    check = NoneCheck()

    with pytest.raises(IllegalArgumentError) as exc_info:
        check.is_correct(object(), None, AttributeName("test_name"))

        assert str(exc_info.value) == expected_message


def test_type_check():
    expected_message = "Attribute test_name for object object should be str."

    check = TypeCheck(str)

    with pytest.raises(IllegalArgumentError) as exc_info:
        check.is_correct(object(), INT, AttributeName("test_name"))

        assert str(exc_info.value) == expected_message


def test_type_check_type_hint():
    expected_message = "Attribute test_name for object object should be typing.Union[str, bool]."

    check = TypeCheck(Union[str, bool])

    with pytest.raises(IllegalArgumentError) as exc_info:
        check.is_correct(object(), INT, AttributeName("test_name"))

        assert str(exc_info.value) == expected_message


def test_type_check_type_var():
    expected_message = "Attribute test_name for object object should be T."

    check = TypeCheck(T)

    with pytest.raises(IllegalArgumentError) as exc_info:
        check.is_correct(object(), INT, AttributeName("test_name"))

        assert str(exc_info.value) == expected_message


def test_immutable_check():
    class TestClass:
        def __init__(self, test_attr):
            self._test_attr = test_attr

    test_obj = TestClass("test_message")

    expected_message = "Attribute test_attr for TestClass object cannot be changed."

    check = ImmutableCheck()

    with pytest.raises(IllegalArgumentError) as exc_info:
        check.is_correct(test_obj, INT, AttributeName("test_attr"))

        assert str(exc_info.value) == expected_message


def test_frame_immutable_check():
    class TestClass:
        def __init__(self, test_attr):
            self._test_attr = test_attr

    test_obj = TestClass("test_message")

    expected_message = "Attribute test_attr for TestClass object cannot be changed."

    valid_check = FrameImmutableCheck(__file__, "test_frame_immutable_check")
    invalid_check = FrameImmutableCheck("filename", "function")

    valid_check.is_correct(test_obj, INT, AttributeName("test_attr"))

    with pytest.raises(IllegalArgumentError) as exc_info:
        invalid_check.is_correct(test_obj, INT, AttributeName("test_attr"))

        assert str(exc_info.value) == expected_message


def test_format_check():
    expected_message = "Attribute test_name for object object should not contain special symbols."

    check = FormatCheck(r"[\w]*")

    with pytest.raises(IllegalArgumentError) as exc_info:
        check.is_correct(object(), "hello/", AttributeName("test_name"))

        assert str(exc_info.value) == expected_message


def test_range_check_larger():
    min_value = float(0)
    test_value = -1

    expected_message = f"Attribute test_name for object object should be large than {min_value}."

    check = RangeCheck(min_value=min_value)

    with pytest.raises(IllegalArgumentError) as exc_info:
        check.is_correct(object(), test_value, AttributeName("test_name"))

        assert str(exc_info.value) == expected_message


def test_range_check_smaller():
    max_value = 1.0
    test_value = 1.1

    expected_message = f"Attribute test_name for object object should be smaller than {max_value}."

    check = RangeCheck(max_value=max_value)

    with pytest.raises(IllegalArgumentError) as exc_info:
        check.is_correct(object(), test_value, AttributeName("test_name"))

        assert str(exc_info.value) == expected_message
