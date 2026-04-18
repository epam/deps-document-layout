from random import randint, uniform
from uuid import uuid4

from deps_document_layout.model import EntityId, Image, ParsingType, Point
from deps_document_layout.serializers.document_layout import SerializedImage

FIRST_ELEMENT = 0


def test_from_model__success(images):
    image = images[FIRST_ELEMENT]

    result = SerializedImage.from_model(image)

    assert result.id == image.id()
    assert result.order == image.order
    assert result.title == image.title
    assert result.file_path == image.file_path
    assert isinstance(result.polygon, list)
    assert result.description == image.description
    assert result.dict(by_alias=True) == {
        "id": image.id(),
        "filePath": "1",
        "order": 0,
        "polygon": [{"x": 0.2, "y": 0.0}, {"x": 0.3, "y": 0.1}],
        "title": "image1",
        "description": image.description,
    }


def test_to_model__success(images):
    image = images[FIRST_ELEMENT]

    result = SerializedImage.from_model(image).to_model()

    assert result.id == image.id
    assert result.order == image.order
    assert result.title == image.title
    assert result.file_path == image.file_path
    assert result.polygon == image.polygon
    assert result.description == image.description


def test_to_dict__success(image_dict):
    page_id = uuid4().hex
    parsing_type = ParsingType.TESSERACT

    result = SerializedImage(**image_dict).to_dict(page_id=page_id, parsing_type=parsing_type)

    assert result["id"] == image_dict["id"]
    assert result["order"] == image_dict["order"]
    assert result["title"] == image_dict["title"]
    assert result["file_path"] == image_dict["filePath"]
    assert result["page_id"] == page_id
    assert result["parsing_type"] == parsing_type
    assert isinstance(result["polygon"][FIRST_ELEMENT], dict)
    assert len(result["polygon"]) == len(image_dict["polygon"])
    assert result["description"] == image_dict["description"]


def test_from_model__without_optional__success():
    point = Point(x=uniform(0.0, 1.0), y=uniform(0.0, 1.0))
    image = Image(id_=EntityId(), order=randint(0, 10), file_path=uuid4().hex, polygon=(point,))

    result = SerializedImage.from_model(image)

    assert result.id == image.id()
    assert result.order == image.order
    assert result.title is None
    assert result.file_path == image.file_path
    assert isinstance(result.polygon, list)
    assert result.description is None
    assert result.dict(by_alias=True) == {
        "id": image.id(),
        "filePath": image.file_path,
        "order": image.order,
        "polygon": [{"x": point.x, "y": point.y}],
        "title": None,
        "description": None,
    }
