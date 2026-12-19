"""Authoritative OpenAPI path to public method-name map.

Hand-maintained public surface, consumed by ``generate.py``. Keep in sync
with ``openapi.json``; the generator asserts full coverage.
"""

PATH_METHOD_NAMES: dict[str, str] = {
    "/users/username/{username}": "user_by_username",
    "/users/{user_id}": "user",
    "/users/{user_id}/followers": "user_followers",
    "/users/{user_id}/following": "user_following",
    "/users/{user_id}/posts": "user_posts",
    "/users/{user_id}/reels": "user_reels",
    "/users/{user_id}/longform": "user_longform",
    "/users/{user_id}/tagged": "user_tagged",
    "/users/{user_id}/stories": "user_stories",
    "/users/{user_id}/highlights": "user_highlights",
    "/users/{user_id}/reposts": "user_reposts",
    "/users/{user_id}/about": "user_about",
    "/users/{user_id}/similar": "user_similar",
    "/posts/counts": "post_counts",
    "/posts/{post_id}": "post",
    "/posts/{post_id}/comments": "post_comments",
    "/posts/{post_id}/likers": "post_likers",
    "/posts/{post_id}/likers/all": "post_likers_all",
    "/posts/{post_id}/insights": "post_insights",
    "/comments/{comment_id}/replies": "comment_replies",
    "/comments/{comment_id}/likers": "comment_likers",
    "/search/users": "search_users",
    "/search/hashtags": "search_hashtags",
    "/search/audio": "search_audio",
    "/search/top": "search_top",
    "/search/places": "search_places",
    "/search/reels": "search_reels",
    "/hashtags/{name}": "hashtag",
    "/hashtags/{name}/top": "hashtag_top",
    "/hashtags/{name}/recent": "hashtag_recent",
    "/hashtags/{name}/reels": "hashtag_reels",
    "/locations/{location_id}": "location",
    "/locations/{location_id}/top": "location_top",
    "/locations/{location_id}/recent": "location_recent",
    "/highlights/{highlight_id}": "highlight",
    "/stories/{story_id}": "story",
    "/stories/templates/{template_id}": "story_template",
    "/stories/templates/{template_id}/participants": (
        "story_template_participants"
    ),
    "/stories/templates/{template_id}/stories": "story_template_stories",
    "/audio/trending": "audio_trending",
    "/audio/{audio_id}": "audio",
    "/audio/{audio_id}/medias": "audio_medias",
    "/resolve/media": "resolve_media",
    "/oembed": "oembed",
    "/tiktok_web/users/{identifier}": "tiktok_web_get_user",
    "/tiktok_web/users/{identifier}/suggested": (
        "tiktok_web_get_suggested_users"
    ),
    "/tiktok_web/users/{identifier}/posts": "tiktok_web_get_user_posts",
    "/tiktok_web/users/{identifier}/reposts": "tiktok_web_get_user_reposts",
    "/tiktok_web/users/{identifier}/followers": "tiktok_web_get_followers",
    "/tiktok_web/users/{identifier}/following": "tiktok_web_get_following",
    "/tiktok_web/users/{identifier}/liked": "tiktok_web_get_liked_posts",
    "/tiktok_web/users/{identifier}/playlists": "tiktok_web_get_playlists",
    "/tiktok_web/users/{identifier}/stories": "tiktok_web_get_stories",
    "/tiktok_web/users/{identifier}/drama_list": "tiktok_web_get_drama_list",
    "/tiktok_web/posts/{id}/comments": "tiktok_web_get_comments",
    "/tiktok_web/posts/{id}/comments/{comment_id}/replies": (
        "tiktok_web_get_comment_replies"
    ),
    "/tiktok_web/music/{id}": "tiktok_web_get_music",
    "/tiktok_web/music/{id}/posts": "tiktok_web_get_music_posts",
    "/tiktok_web/hashtag/{id}": "tiktok_web_get_hashtag",
    "/tiktok_web/hashtag/{id}/posts": "tiktok_web_get_hashtag_posts",
    "/tiktok_web/live/{room_id}": "tiktok_web_get_live_room",
    "/tiktok_web/search": "tiktok_web_search",
    "/tiktok_web/posts/{id}": "tiktok_web_get_post",
    "/system/health": "health",
    "/system/balance": "balance",
}

PATH_METHOD_NAMES.update(
    {
        path.replace("/tiktok_web/", "/tiktok/"): name.replace(
            "tiktok_web_", "tiktok_"
        )
        for path, name in PATH_METHOD_NAMES.items()
        if path.startswith("/tiktok_web/")
    }
)
PATH_METHOD_NAMES.update(
    {
        "/tiktok/users/{identifier}/livestream": "tiktok_get_livestream",
        "/tiktok/search/suggestions": "tiktok_search_suggestions",
    }
)
