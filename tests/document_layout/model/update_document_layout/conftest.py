from random import random
from typing import Callable

import pytest
from faker.proxy import Faker

from deps_document_layout.model import (
    CellUpdateData,
    EntityId,
    LineUpdateData,
    Point,
    Polygon,
)
from tests.data.document_layout import page1_id, page_1_table_id, paragraph1_id

FIRST_ELEMENT: int = 0


@pytest.fixture
def page_id() -> EntityId:
    return EntityId(page1_id)


@pytest.fixture
def paragraph_id() -> EntityId:
    return EntityId(paragraph1_id)


@pytest.fixture
def table_id() -> EntityId:
    return EntityId(page_1_table_id)


@pytest.fixture
def polygon_factory() -> Callable[[], Polygon]:
    return lambda: (Point(x=random(), y=random()), Point(x=random(), y=random()))


@pytest.fixture
def line_update_data(faker: Faker, polygon_factory) -> LineUpdateData:
    return LineUpdateData(content=faker.text(max_nb_chars=30), polygon=polygon_factory(), order=0)


@pytest.fixture
def line_update_data_with_empty_polygon(faker: Faker, polygon_factory) -> LineUpdateData:
    return LineUpdateData(content=faker.text(max_nb_chars=30), polygon=(), order=0)


@pytest.fixture
def lines_to_update(faker: Faker, polygon_factory, line_update_data) -> list[LineUpdateData]:
    return [
        line_update_data,
        LineUpdateData(content=faker.text(max_nb_chars=30), polygon=polygon_factory(), order=1),
    ]


@pytest.fixture
def cell_update_data(faker: Faker) -> CellUpdateData:
    return CellUpdateData(content=faker.text(max_nb_chars=30), row_index=1, column_index=1)


@pytest.fixture
def cells_to_update(cell_update_data) -> list[CellUpdateData]:
    return [cell_update_data]
