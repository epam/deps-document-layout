import pytest

from deps_document_layout.model import Blurring, Thresholding, TransformationsBuilder


def test_transformations_builder():
    thresholding = Thresholding(low_value=1, high_value=2, flag=1)
    blurring = Blurring(kernel=(1, 2), sigma=1.0)
    grayscaling = True
    orientation = "orientation"
    angle = 0.3

    transformations_builder = (
        TransformationsBuilder()
        .with_thresholding(low_value=thresholding.low_value, high_value=thresholding.high_value, flag=thresholding.flag)
        .with_blurring(kernel=blurring.kernel, sigma=blurring.sigma)
        .with_orientation(orientation)
        .with_angle(angle)
    )

    if grayscaling:
        transformations_builder = transformations_builder.with_grayscaling()

    transformations = transformations_builder.build()

    assert transformations.angle == angle
    assert transformations.thresholding == thresholding
    assert transformations.blurring == blurring
    assert transformations.orientation == orientation
    assert transformations.grayscaling == grayscaling


def test_transformations_builder__parent_method_unavailable():
    with pytest.raises(AttributeError):
        TransformationsBuilder().with_image()
