from abc import ABC

from ....shared import EntityId, Guard, ImmutableCheck, RangeCheck

__all__ = ["BasePageElement"]


class BasePageElement(ABC):
    id = Guard[EntityId](EntityId, ImmutableCheck())
    order = Guard[int](int, ImmutableCheck(), RangeCheck(min_value=0))

    def __init__(
        self,
        id_: EntityId,
        order: int,
    ) -> None:
        self.id = id_
        self.order = order

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.id == other.id and self.order == other.order

    def __repr__(self) -> str:
        return f"<class '{self.__class__.__name__}'>: {self.id = }, {self.order = }, "
