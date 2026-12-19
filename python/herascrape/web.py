"""Stable TikTok Web response fields. Extra fields remain in the raw JSON."""

from typing import TypedDict
from urllib.parse import quote

from .records import Record


class UserInfo(TypedDict):
    user: Record


class User(TypedDict):
    userInfo: UserInfo


class ItemInfo(TypedDict):
    itemStruct: Record


class Post(TypedDict):
    itemInfo: ItemInfo


class MusicInfo(TypedDict):
    music: Record


class Music(TypedDict):
    musicInfo: MusicInfo


class ChallengeInfo(TypedDict):
    challenge: Record


class Hashtag(TypedDict):
    challengeInfo: ChallengeInfo


class Live(TypedDict):
    data: Record


class Paging(TypedDict, total=False):
    cursor: str | int
    hasMore: bool
    minCursor: str | int
    maxCursor: str | int


class Users(Paging):
    userList: list[Record]


class Posts(Paging):
    itemList: list[Record]


class Playlists(Paging):
    playList: list[Record]


class Dramas(Paging):
    dramaList: list[Record]


class Comments(Paging):
    comments: list[Record]


class Search(Paging, total=False):
    has_more: bool | int
    search_id: str
    data: list[Record]
    user_list: list[Record]
    item_list: list[Record]
    music_list: list[Record]
    live_list: list[Record]
    itemList: list[Record]
    userList: list[Record]


def segment(*, value: str) -> str:
    if not value or value in {".", ".."} or "/" in value or "\\" in value:
        raise ValueError("Supply a single nonempty identifier")
    return quote(string=value, safe="")


def headers(
    *, region: str | None = None, doc_based: bool = False
) -> dict[str, str]:
    if region is not None:
        if len(region) != 2 or not region.isascii() or not region.isalpha():
            raise ValueError("Use a two-letter country code")
        return {"X-Region": region.upper()}
    return {"X-Doc-Based": "true"} if doc_based else {}
