from typing import Any

from deps_document_layout.model import EntityId, Group

from ..configured_base_serializer import ConfiguredBaseSerializer

__all__ = ["SerializedGroup"]


class SerializedGroup(ConfiguredBaseSerializer):
    id: str
    name: str
    members: set[str]

    @classmethod
    def from_model(cls, group: Group) -> "SerializedGroup":
        return cls(id=group.id(), name=group.name, members={m() for m in group.members})

    def to_model(self) -> Group:
        return Group(id_=EntityId(self.id), name=self.name, members=frozenset(EntityId(m) for m in self.members))

    def to_dict(self) -> dict[str, Any]:
        return {"id": self.id, "name": self.name, "members": sorted(self.members)}
