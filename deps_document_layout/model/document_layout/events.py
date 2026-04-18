from dataclasses import dataclass

__all__ = ["DocumentLayoutCreated"]


@dataclass
class DocumentLayoutCreated:
    id: str
    tenant_id: str
