# TikTok and TikTok Web

Both clients use the same `HERASCRAPE_API_KEY` environment variable.
Choose a namespace for each request. Calling both services as shown here
makes two independent requests.

```python
from herascrape import Client

with Client() as client:
    posts = client.tiktok.get_user_posts(identifier="jakepaul", count=5)
    web = client.tiktok_web.get_user_posts(identifier="jakepaul", count=5)
    print(posts.get("aweme_list"), web.get("itemList"))
```

The client returns the payload directly. TikTok posts use `aweme_list` and
`aweme_id`. TikTok Web posts use `itemList` and `id`. Keep identifiers as
strings. For a second page, pass `max_cursor` as `cursor` on TikTok when
`has_more` is true or 1. On TikTok Web, pass `cursor` when `hasMore` is true.

## Asynchronous calls

```python
import asyncio

from herascrape import AsyncClient


async def main() -> None:
    async with AsyncClient() as client:
        profile = await client.tiktok.get_user(identifier="jakepaul")
        print(profile)


asyncio.run(main())
```

## Methods

`client.tiktok` provides 21 methods. `client.tiktok_web` shares the first
19. Only the Web version of `get_post` accepts `doc_based=True`.

| Group | Python |
| --- | --- |
| Creators | `get_user`, `get_user_posts`, `get_user_reposts`, `get_suggested_users` |
| Lists | `get_followers`, `get_following`, `get_liked_posts`, `get_playlists`, `get_stories`, `get_drama_list` |
| Posts and comments | `get_post`, `get_comments`, `get_comment_replies` |
| Music and hashtags | `get_music`, `get_music_posts`, `get_hashtag`, `get_hashtag_posts` |
| Search and LIVE room by ID | `search`, `get_live_room` |
| TikTok only | `search_suggestions`, `get_livestream` |

Use `get_livestream(identifier="jakepaul")` for a host’s current broadcast.
If you already have a room ID, use `get_live_room(room_id=...)` instead.
For request parameters and field definitions, see the
[TikTok](https://herascrape.com/docs/api/tiktok-api) and
[TikTok Web](https://herascrape.com/docs/api/tiktok) references.
