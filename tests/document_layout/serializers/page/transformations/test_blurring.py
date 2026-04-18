from random import randint, uniform

from deps_document_layout.model.document_layout import Blurring
from deps_document_layout.serializers.document_layout import SerializedBlurring


def test_from_model__success():
    blurring = Blurring(kernel=(1, 2), sigma=1.0)

    result = SerializedBlurring.from_model(blurring)

    assert result.kernel == list(blurring.kernel)
    assert result.sigma == blurring.sigma
    assert result.dict(by_alias=True) == {"kernel": [1, 2], "sigma": 1.0}


def test_to_dict__success():
    kernel = [randint(1, 100), randint(1, 100)]
    sigma = uniform(0.0, 5.0)
    result = SerializedBlurring(kernel=kernel, sigma=sigma).to_dict()

    assert result["kernel"] == kernel
    assert result["sigma"] == sigma
