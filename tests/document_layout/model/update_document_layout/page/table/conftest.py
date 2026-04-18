import pytest

from deps_document_layout.model import Table


@pytest.fixture
def table(page, table_id) -> Table:
    return page.table_of_id(table_id)
