from random import randint

from deps_document_layout.model.document_layout import Thresholding
from deps_document_layout.serializers.document_layout import SerializedThresholding


def test_from_model__success():
    thresholding = Thresholding(low_value=1, high_value=2, flag=1)

    result = SerializedThresholding.from_model(thresholding)

    assert result.low_value == thresholding.low_value
    assert result.high_value == thresholding.high_value
    assert result.flag == thresholding.flag
    assert result.dict(by_alias=True) == {"flag": 1, "highValue": 2, "lowValue": 1}


def test_to_dict__success():
    low_value = randint(1, 100)
    high_value = randint(1, 100)
    flag = randint(1, 100)
    result = SerializedThresholding(low_value=low_value, high_value=high_value, flag=flag).to_dict()

    assert result["low_value"] == low_value
    assert result["high_value"] == high_value
    assert result["flag"] == flag
