from ....shared import EntityId, Guard, ImmutableCheck

__all__ = ["Group"]


class Group:
    id = Guard[EntityId](EntityId, ImmutableCheck())
    name = Guard[str](str, ImmutableCheck())
    members = Guard[frozenset[EntityId]](frozenset, ImmutableCheck())

    def __init__(self, id_: EntityId, name: str, members: frozenset[EntityId]):
        self.id = id_
        self.name = name
        self.members = members

    def __repr__(self):
        return f"<class '{self.__class__.__name__}': {self.id() = }, {self.name = }, {self.members =}>"

    def __eq__(self, other):
        return self.id == other.id and self.name == other.name and self.members == other.members

    def clone(self, members_map: dict[EntityId, EntityId]) -> "Group":
        return self.__class__(
            id_=EntityId(),
            name=self.name,
            members=frozenset((members_map[member] for member in self.members)),
        )
