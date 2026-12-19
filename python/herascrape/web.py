"""Stable TikTok Web response fields. Extra fields remain in the raw JSON."""

from typing import TypedDict
from urllib.parse import quote

from . import records


class _Stats(TypedDict, total=False):
    stats: records.CreatorStats
    statsV2: records.CreatorStatsV2


class UserInfo(_Stats):
    user: records.Creator


class User(TypedDict):
    userInfo: UserInfo


class ItemInfo(TypedDict):
    itemStruct: records.TikTokPost


class Post(TypedDict):
    itemInfo: ItemInfo


class MusicInfo(TypedDict):
    music: records.Music


class Music(TypedDict):
    musicInfo: MusicInfo


class _ChallengeStats(TypedDict, total=False):
    stats: records.ChallengeStats


class ChallengeInfo(_ChallengeStats):
    challenge: records.Challenge


class Hashtag(TypedDict):
    challengeInfo: ChallengeInfo


class Live(TypedDict):
    data: records.Room


class Paging(TypedDict, total=False):
    cursor: str | int
    hasMore: bool
    minCursor: str | int
    maxCursor: str | int


class Users(Paging):
    userList: list[records.CreatorEntry]


class Posts(Paging):
    itemList: list[records.TikTokPost]


class Playlists(Paging):
    playList: list[records.Playlist]


class Dramas(Paging):
    dramaList: list[records.Drama]


class Comments(Paging):
    comments: list[records.TikTokComment]


class Search(Paging, total=False):
    has_more: bool | int
    search_id: str
    data: list[records.SearchHit]
    user_list: list[records.CreatorEntry]
    item_list: list[records.TikTokPost]
    music_list: list[records.Music]
    live_list: list[records.Room]
    itemList: list[records.TikTokPost]
    userList: list[records.CreatorEntry]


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
