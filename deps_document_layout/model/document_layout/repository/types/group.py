from typing import TypedDict

__all__ = ["RawGroup"]


class RawGroup(TypedDict):
    id: str
    name: str
    members: list[str]
