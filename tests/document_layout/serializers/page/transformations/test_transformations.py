from deps_document_layout.model.document_layout import Transformations
from deps_document_layout.serializers.document_layout import (
    SerializedBlurring,
    SerializedThresholding,
    SerializedTransformations,
)


def test_from_model__success(transformations: Transformations):
    result = SerializedTransformations.from_model(transformations)

    assert result.angle == transformations.angle
    assert result.orientation == transformations.orientation
    assert result.grayscaling == transformations.grayscaling
    assert isinstance(result.blurring, SerializedBlurring)
    assert isinstance(result.thresholding, SerializedThresholding)
    assert result.dict(by_alias=True) == {
        "angle": 0.3,
        "blurring": {"kernel": [1, 2], "sigma": 1.0},
        "grayscaling": True,
        "orientation": "orientation",
        "thresholding": {"flag": 1, "highValue": 2, "lowValue": 1},
    }


def test_to_dict__without_optional__success():
    result = SerializedTransformations().to_dict()

    assert result["angle"] is None
    assert result["orientation"] is None
    assert result["grayscaling"] == False
    assert result["blurring"] is None
    assert result["thresholding"] is None


def test_to_dict__with_optional__success(transformations_dict):
    result = SerializedTransformations(**transformations_dict).to_dict()

    assert result["angle"] == transformations_dict["angle"]
    assert result["orientation"] == transformations_dict["orientation"]
    assert result["grayscaling"] == transformations_dict["grayscaling"]
    assert isinstance(result["blurring"], dict)
    assert isinstance(result["thresholding"], dict)
