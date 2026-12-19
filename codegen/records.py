"""Shared response fields for Python TypedDict and TypeScript clients."""

FIELDS = {
    "Image": "url:str width:int height:int",
    "BioLink": "url:str title:str",
    "User": (
        "pk:Id id:Id username:str full_name:str biography:str external_url:str "
        "bio_links:BioLink[] follower_count:int following_count:int "
        "media_count:int is_private:bool is_verified:bool is_business:bool "
        "profile_pic_url:str hd_profile_pic_versions:Image[] category:str "
        "public_email:str pronouns:str[]"
    ),
    "Location": (
        "pk:Id id:Id name:str address:str city:str lat:float lng:float "
        "category:str website:str phone:str location_city:str "
        "location_address:str"
    ),
    "Place": "location:Location title:str subtitle:str",
    "Hashtag": (
        "id:Id name:str media_count:int formatted_media_count:str "
        "is_trending:bool profile_pic_url:str"
    ),
    "Comment": (
        "pk:Id id:Id text:str user:User created_at:int "
        "comment_like_count:int child_comment_count:int"
    ),
    "ImageVersions": "candidates:Image[]",
    "Media": (
        "pk:Id id:Id media_type:int image_versions2:ImageVersions "
        "video_versions:Image[]"
    ),
    "Post": (
        "pk:Id id:Id code:str taken_at:int media_type:int product_type:str "
        "caption:Comment? like_count:int? comment_count:int? play_count:int? "
        "user:User carousel_media:Media[] video_versions:Image[] "
        "image_versions2:ImageVersions location:Location? "
        "coauthor_producers:User[]"
    ),
    "Highlight": (
        "id:Id title:str created_at:int is_pinned_highlight:bool "
        "media_count:int user:User cover_media:Media"
    ),
    "About": (
        "date_joined:str country:str is_verified:bool "
        "former_usernames:str[] former_usernames_count:int "
        "details:str[]"
    ),
    "GridItem": "media:Post",
    "Feed": (
        "items:Post[] next_max_id:str? more_available:bool "
        "profile_grid_items:GridItem[] pinned_profile_grid_items_ids:str[]"
    ),
    "UserPosts": (
        "feed:Feed posts:PostMap items:Post[] longform:Post[] "
        "next_cursor:str? has_more:bool"
    ),
    "Counts": "items:Post[]",
    "PostComments": (
        "comments:Comment[] has_more:bool has_more_comments:bool "
        "next_min_id:str? media_pk:str"
    ),
    "Insights": (
        "like_count:int? comment_count:int? media_type:int "
        "taken_at:int ad_media:Record?"
    ),
    "Track": (
        "id:Id title:str display_artist:str duration_in_ms:int "
        "progressive_download_url:str"
    ),
    "Audio": "track:Track audio_cluster_id:Id title:str artist_name:str",
    "Edge": "node:User|Hashtag|Post|Location",
    "SearchTop": "edges:Edge[] next_cursor:str? search_context:Context",
    "StoryTemplate": (
        "original_prompt:str author_attribution_setting:str disclaimer_text:str"
    ),
    "OEmbed": (
        "author_id:Id author_name:str reel_id:Id media_id:Id "
        "can_view:bool title:str html:str thumbnail_url:str"
    ),
    "Health": "status:str",
    "Creator": (
        "id:str uniqueId:str nickname:str secUid:str signature:str "
        "verified:bool "
        "privateAccount:bool avatarLarger:str avatarMedium:str avatarThumb:str "
        "createTime:int language:str region:str isOrganization:bool"
    ),
    "CreatorStats": (
        "followerCount:int followingCount:int heartCount:int "
        "heart:int videoCount:int diggCount:int friendCount:int"
    ),
    "CreatorStatsV2": (
        "followerCount:str followingCount:str heartCount:str "
        "heart:str videoCount:str diggCount:str friendCount:str"
    ),
    "PostStatsV2": (
        "diggCount:str commentCount:str playCount:str "
        "shareCount:str collectCount:str"
    ),
    "PostStats": (
        "diggCount:int commentCount:int playCount:int "
        "shareCount:int collectCount:Id"
    ),
    "Video": (
        "id:str duration:int width:int height:int cover:str "
        "originCover:str dynamicCover:str playAddr:str "
        "downloadAddr:str"
    ),
    "Music": (
        "id:str title:str authorName:str duration:int original:bool "
        "playUrl:str coverLarge:str coverMedium:str"
    ),
    "Challenge": "id:str title:str desc:str coverLarger:str",
    "ChallengeStats": "videoCount:int viewCount:int",
    "TikTokPost": (
        "id:str desc:str createTime:Id author:Creator authorStats:CreatorStats "
        "stats:PostStats statsV2:PostStatsV2 video:Video music:Music "
        "challenges:Challenge[] "
        "locationCreated:str diversificationLabels:str[]"
    ),
    "CommentAuthor": "uid:str unique_id:str nickname:str sec_uid:str",
    "TikTokComment": (
        "cid:str text:str aweme_id:str create_time:int "
        "digg_count:int reply_comment_total:int user:CommentAuthor"
    ),
    "Playlist": "id:str mixId:str mixName:str videoCount:int cover:str",
    "Drama": "id:str title:str cover:str",
    "Room": "id:Id title:str status:int user_count:int owner:Creator",
    "SearchHit": "type:int item:TikTokPost",
    "CreatorEntry": "user:Creator stats:CreatorStats",
}

PAGES = {
    "Users": ("User", ""),
    "FollowList": ("User", "list_hidden:bool"),
    "Likers": ("User", "truncated:bool?"),
    "Posts": ("Post", ""),
    "Reels": ("Post", "longform:Post[]"),
    "Stories": ("Post", "broadcast:Record?"),
    "Highlights": ("Highlight", ""),
    "HighlightMedia": ("Post", "highlight:Highlight?"),
    "Replies": ("Comment", "parent_comment:Comment?"),
    "SearchUsers": ("User", "search_context:Context"),
    "Hashtags": ("Hashtag", "search_context:Context"),
    "Tracks": ("Audio", "search_context:Context"),
    "Places": ("Place", ""),
    "Trending": ("Audio", ""),
}
RESULTS = {
    "User": "user user_by_username",
    "FollowList": "user_followers user_following",
    "UserPosts": "user_posts",
    "Reels": "user_reels",
    "Posts": (
        "user_longform user_tagged user_reposts "
        "hashtag_top location_top location_recent audio_medias "
        "story_template_stories"
    ),
    "Stories": "user_stories",
    "Highlights": "user_highlights",
    "About": "user_about",
    "Users": (
        "user_similar post_likers comment_likers story_template_participants"
    ),
    "Counts": "post_counts",
    "Post": "post story",
    "PostComments": "post_comments",
    "Likers": "post_likers_all",
    "Insights": "post_insights",
    "Replies": "comment_replies",
    "SearchUsers": "search_users",
    "Hashtags": "search_hashtags",
    "Tracks": "search_audio",
    "SearchTop": "search_top",
    "Places": "search_places",
    "Hashtag": "hashtag",
    "Location": "location",
    "HighlightMedia": "highlight",
    "StoryTemplate": "story_template",
    "Trending": "audio_trending",
    "Audio": "audio",
    "OEmbed": "oembed",
    "Health": "health",
}
RESPONSE = {
    name: result for result, names in RESULTS.items() for name in names.split()
}


def item_for(*, name: str) -> str:
    if name == "search_top":
        return "Edge"
    return PAGES[RESPONSE[name]][0]


def _field_type(*, kind: str, ts: bool) -> str:
    if kind.endswith("[]"):
        inner = _field_type(kind=kind[:-2], ts=ts)
        return f"Array<{inner}>" if ts else f"list[{inner}]"
    if kind.endswith("?"):
        return _field_type(kind=kind[:-1], ts=ts) + (
            " | null" if ts else " | None"
        )
    if ts:
        return {
            "str": "string",
            "bool": "boolean",
            "int": "number",
            "float": "number",
            "Record": "Data",
            "PostMap": "Record<string, Post>",
        }.get(kind, kind)
    return "dict[str, Post]" if kind == "PostMap" else kind


def render(*, ts: bool) -> str:
    lines = (
        [
            "// generated by codegen/generate.py — do not edit",
            'import type { Json } from "./errors";',
            "type Data = Record<string, Json>;",
            "type Id = string | number;",
            "type Context = Record<string, string|null>;",
        ]
        if ts
        else [
            "# generated by codegen/generate.py — do not edit",
            "from typing import TypedDict",
            'Json = str | int | float | bool | None | list["Json"]'
            ' | dict[str, "Json"]',
            "Record = dict[str, Json]",
            "Id = str | int",
            "Context = dict[str, str | None]",
        ]
    )
    definitions = dict(FIELDS)
    for page, (item, extra) in PAGES.items():
        definitions[page] = (
            f"items:{item}[] next_cursor:str? has_more:bool {extra}"
        )
    for name, fields in definitions.items():
        required = name in PAGES or name in {"Counts", "SearchTop", "Health"}
        if ts:
            lines.append(f"export type {name} = Data & {{")
        else:
            optional = "" if required else ", total=False"
            lines.append(f"class {name}(TypedDict{optional}):")
        for pair in fields.split():
            key, kind = pair.split(":")
            value = _field_type(kind=kind, ts=ts)
            if ts:
                lines.append(f"{key}{'' if required else '?'}: {value};")
            else:
                lines.append(f"    {key}: {value}")
        if ts:
            lines.append("};")
        lines.append("")
    lines.append(
        "export type SearchUser = User;" if ts else "SearchUser = User"
    )
    return "\n".join(lines) + "\n"
