"""Typed views of TikTok responses. Other native fields remain in the JSON."""

from typing import TypedDict

from .records import Id, Json, Record


class Response(TypedDict, total=False):
    status_code: int
    status_msg: str
    extra: Record
    log_pb: Record


class Paging(Response, total=False):
    cursor: Id | None
    min_cursor: Id
    max_cursor: Id
    min_time: Id
    max_time: Id
    has_more: bool | int


class Creator(TypedDict, total=False):
    uid: str
    sec_uid: str
    unique_id: str
    nickname: str
    signature: str
    region: str
    account_region: str
    room_id: Id
    follower_count: int
    following_count: int
    aweme_count: int
    verified: bool


class User(Response, total=False):
    """Profile sections vary with the public information available."""

    common: Record
    header: Record
    nav_bar: Record
    profile_tab: Record


class Users(Paging, total=False):
    """Check status_code for hidden lists before counting results."""

    followers: list[Creator] | None
    followings: list[Creator] | None
    users: list[Creator] | None


class Statistics(TypedDict, total=False):
    play_count: int
    digg_count: int
    comment_count: int
    share_count: int
    collect_count: int


class Sound(TypedDict, total=False):
    sec_uid: str
    title: str
    author: str
    album: str
    audition_duration: int
    artists: list[Record]
    binded_challenge_id: Id


class Clip(TypedDict, total=False):
    aweme_id: str
    desc: str
    region: str
    create_time: int
    author: Creator
    statistics: Statistics
    music: Sound
    video: Record


class Post(Response, total=False):
    aweme_detail: Clip


class Posts(Paging, total=False):
    """Private likes can return status_code 7 without an aweme_list."""

    aweme_list: list[Clip] | None


class StoryList(TypedDict, total=False):
    all_viewed: bool
    current_position: int
    has_more_after: bool
    has_more_before: bool
    max_cursor: Id
    min_cursor: Id
    stories: list[Clip] | None
    total_count: int


class Stories(Response, total=False):
    user_story: StoryList | None


class Playlist(TypedDict, total=False):
    mix_id: str
    name: str
    icon: Record
    statistic: Record
    status: Record
    mix_type: int
    last_add_video_timestamp: int


class Playlists(Paging, total=False):
    mix_list: list[Playlist] | None


class Drama(TypedDict, total=False):
    collection_id: Id
    title: str
    category: int
    cover: Record
    full_video_ids: list[Id]
    num_videos: int
    num_watched: int
    is_limited_free: bool


class Dramas(Paging, total=False):
    collection_list: list[Drama] | None


class Comment(TypedDict, total=False):
    cid: str
    aweme_id: str
    text: str
    user: Creator
    create_time: int
    digg_count: int
    reply_comment_total: int
    author_pin: bool
    comment_language: str


class Comments(Paging, total=False):
    comments: list[Comment] | None
    total: int
    has_filtered_comments: bool


class Music(Response, total=False):
    music_info: Sound


class Challenge(TypedDict, total=False):
    cid: str
    cha_name: str
    desc: str
    author: Creator
    is_commerce: bool
    hashtag_profile: str


class Hashtag(Response, total=False):
    ch_info: Challenge


class Room(TypedDict, total=False):
    id: Id
    id_str: str
    owner: Creator
    status: int
    user_count: int
    title: str
    hashtag: Record
    stats: Record


class Live(Response, total=False):
    data: Room
    room: Room
    room_id: Id


class Anchor(TypedDict, total=False):
    owner_user_info: Creator
    live_info: Json
    extra: Json


class SearchHit(TypedDict, total=False):
    type: int | str
    doc_id: Id
    doc_type: int
    aweme_info: Clip
    search_aweme_info: Record
    card_profile: Record
    anchor: Anchor


class Suggestion(TypedDict, total=False):
    content: str
    sug_type: str
    word_record: Record
    highlight_pos: list[Json]
    pos: list[Json]
    rich_sug_sec_pos: str | None


class SearchPage(Paging, total=False):
    keyword: str
    search_id: str | None
    type: str


class Search(SearchPage, total=False):
    results: list[SearchHit]


class Suggestions(SearchPage, total=False):
    results: list[Suggestion]
