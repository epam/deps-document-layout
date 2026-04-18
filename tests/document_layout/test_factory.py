from deps_document_layout.model.document_layout import (
    DocumentLayoutCreated,
    DocumentLayoutFactory,
)


def test_factory(document_layout_id, tenant_id):
    dl = DocumentLayoutFactory.make_document_layout(
        id_=document_layout_id,
        tenant_id=tenant_id,
    )

    assert dl.id.value == document_layout_id
    assert DocumentLayoutCreated(id=document_layout_id, tenant_id=tenant_id) in dl.events
