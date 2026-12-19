"""Typed records for public API results."""

from typing import TypedDict

Json = str | int | float | bool | None | list["Json"] | dict[str, "Json"]
Record = dict[str, Json]


class SearchUser(TypedDict, total=False):
    pk: str | int
    username: str
    full_name: str
    is_private: bool
    is_verified: bool
    profile_pic_url: str


class SearchUsers(TypedDict):
    items: list[SearchUser]
    next_cursor: str | None
    has_more: bool
    search_context: dict[str, str]
