# herascrape: Instagram, TikTok and TikTok Web API client for Python

`herascrape` is the official Python client for
[herascrape](https://herascrape.com/?utm_source=pypi&utm_medium=readme&utm_campaign=herascrape).
Read public profiles, posts, followers, comments and hashtags from Instagram,
TikTok and TikTok Web with one API key.

```python
from herascrape import Client

client = Client(api_key="hs_live_xxxxxxxx")

user = client.user_by_username(username="instagram")
print(user["username"], user["follower_count"])

for follower in client.iter_user_followers(user["pk"], max_items=100):
    print(follower["username"])
```

- Instagram, TikTok and TikTok Web endpoints, one method each. Instagram lists also support lazy pagination where available.
- Sync (`Client`) and async (`AsyncClient`) with the same surface.
- Typed exception hierarchy: `NotFoundError`, `PrivateAccountError`,
  `RateLimitError` and the rest.
- Retries with backoff, `Retry-After` handling and a client-side rate limiter.
- Typed package (`py.typed`), Python 3.10+, one dependency: `httpx`.

Documentation: [herascrape.com/docs](https://herascrape.com/docs?utm_source=pypi&utm_medium=readme&utm_campaign=herascrape) for the
API, [herascrape.readthedocs.io](https://herascrape.readthedocs.io/) for
this library's reference.

## Platform clients

Instagram, [TikTok](https://herascrape.com/docs/api/tiktok-api) and
[TikTok Web](https://herascrape.com/docs/api/tiktok) share a key, balance
and rate limiter. Existing top-level Instagram calls still work.
Set `HERASCRAPE_API_KEY` in your environment before running the examples.

Standard TikTok calls cost $0.60 per 1,000 successful requests. TikTok Web
costs $0.50 per 1,000, or $0.55 per 1,000 page-based post detail calls. See
[TikTok pricing](https://herascrape.com/docs/getting-started/pricing#tiktok) for billing exceptions.

```python
from herascrape import Client

with Client() as client:
    users = client.instagram.search_users(query="travel")
    posts = client.tiktok.get_user_posts(identifier="jakepaul", count=5)
    web = client.tiktok_web.get_user_posts(identifier="jakepaul", count=5)
    print(posts.get("aweme_list"), web.get("itemList"))
```

`AsyncClient` exposes the same methods with `await`. Pass `doc_based=True`
to `client.tiktok_web.get_post` for page-based detail.

## Install

```bash
pip install herascrape
```

## Authentication

Create a key in the [dashboard](https://herascrape.com/api-keys?utm_source=pypi&utm_medium=readme&utm_campaign=herascrape); the client
sends it in the `x-api-key` header. Pass it to the constructor:

```python
from herascrape import Client

client = Client(api_key="hs_live_xxxxxxxx")
```

Or leave it out and the client reads `HERASCRAPE_API_KEY` from the environment.
With no key in either place, constructing a client raises `AuthenticationError`.
Keep keys out of source control.

Billing is per successful call, and failed calls are not billed. See
[pricing](https://herascrape.com/docs/getting-started/pricing?utm_source=pypi&utm_medium=readme&utm_campaign=herascrape).

## Usage

Every method returns the response `data` as a plain `dict`, exactly as
Instagram sent it. Check an endpoint's *What comes back* section in the
[docs](https://herascrape.com/docs?utm_source=pypi&utm_medium=readme&utm_campaign=herascrape) before mapping fields.

```python
from herascrape import Client

client = Client()

# Profiles: look a username up once, then use the numeric pk.
user = client.user_by_username(username="instagram")
page = client.user_followers(user["pk"])
print(len(page["items"]), page["has_more"], page["next_cursor"])

# Pagination: iter_* walks the pages lazily.
for reel in client.iter_user_reels(user["pk"], max_items=50):
    print(reel["code"])

# Search: session UUIDs are generated for you.
for hit in client.search_users(query="nike")["items"]:
    print(hit["pk"], hit["username"])

# Posts take a pk or a shortcode.
post = client.post("B4XpqViUFUI")
print(post["like_count"], post["comment_count"])

# Convert between a media pk and its shortcode.
print(client.resolve_media(code="B4XpqViUFUI"))
```

Most list responses carry `items`, `next_cursor` and `has_more`. `post_comments`
and `user_posts` keep Instagram's own paging shape, so page those by hand, and
`search_top` returns `edges` with `next_cursor` only; see
the [docs](https://herascrape.com/docs/getting-started/pagination?utm_source=pypi&utm_medium=readme&utm_campaign=herascrape).

### Async

```python
import asyncio

from herascrape import AsyncClient


async def main() -> None:
    async with AsyncClient() as client:
        user = await client.user_by_username(username="instagram")
        async for follower in client.iter_user_followers(
            user["pk"], max_items=100
        ):
            print(follower["username"])


asyncio.run(main())
```

## Errors

Every exception inherits from `HerascrapeError`. API errors are
`HerascrapeAPIError` subclasses carrying `status_code`, `error_code`, `detail`
and `request_id`.

```python
from herascrape import Client, PrivateAccountError, ProfileNotFoundError

client = Client()

try:
    followers = client.user_followers("25025320")
except PrivateAccountError:
    print("private account")
except ProfileNotFoundError:
    print("no such profile")
```

| Exception | When |
| --- | --- |
| `BadRequestError` | 400. `InvalidCursorError` and `InvalidParameterError` are subclasses. |
| `AuthenticationError` | 401. Missing or invalid key. |
| `ForbiddenError` | 403. `PrivateAccountError` is the private-profile case. |
| `NotFoundError` | 404. `ProfileNotFoundError` is the unknown-profile case. |
| `ValidationError` | 422. Per-field messages in `field_errors`. |
| `RateLimitError` | 429. Seconds to wait in `retry_after`, when sent. |
| `ServerError` | 5xx. `InternalError`, `UpstreamError` and `ServiceUnavailableError` are subclasses. |
| `HerascrapeTransportError` | No response: connection failure or timeout. |

## Retries and rate limiting

The client retries connection errors and timeouts, 429, 502, 503 and
`invalid_cursor` up to `max_retries` times (default 3), backing off from 0.5 s
to 8 s with jitter. A 429 with a `Retry-After` header waits that long, capped
at 300 s. It also throttles requests on the client with a token bucket that
defaults to 50 requests per second. Match it to your account's limit, which
all of its API keys share:

```python
from herascrape import Client, RateLimit

client = Client(rate_limit=RateLimit(rate=10, period="s"))
client = Client(rate_limit=None)  # no client-side limit
```

Other constructor options: `timeout` (seconds, default 10), `max_retries`, and
`base_url` (default `https://api.herascrape.com`).

## Endpoints

### TikTok and TikTok Web

`client.tiktok` provides all 21 methods below. The Web client
(`client.tiktok_web`) shares the first 19.
Use a creator identifier for LIVE by host and a numeric room ID for a
specific broadcast. Keep IDs and cursors as strings. For older posts,
pass TikTok’s `max_cursor` or TikTok Web’s `cursor` to the next call on
the same client as `cursor`.

| Group | Python |
| --- | --- |
| Creators | `get_user`, `get_user_posts`, `get_user_reposts`, `get_suggested_users` |
| Lists | `get_followers`, `get_following`, `get_liked_posts`, `get_playlists`, `get_stories`, `get_drama_list` |
| Posts and comments | `get_post`, `get_comments`, `get_comment_replies` |
| Music and hashtags | `get_music`, `get_music_posts`, `get_hashtag`, `get_hashtag_posts` |
| Search and LIVE room by ID | `search`, `get_live_room` |
| TikTok only | `search_suggestions`, `get_livestream` |

### Instagram endpoints

The Instagram endpoints are `GET`s. The full table with paths is in the
[repository README](https://github.com/herascrape/herascrape#endpoints).

| Group | Methods |
| --- | --- |
| Users | `user_by_username`, `user`, `user_followers`, `user_following`, `user_posts`, `user_reels`, `user_tagged`, `user_stories`, `user_highlights`, `user_reposts`, `user_about`, `user_similar` |
| Posts and comments | `post`, `post_comments`, `post_likers`, `post_likers_all`, `post_insights`, `post_counts`, `comment_replies`, `comment_likers` |
| Search | `search_users`, `search_hashtags`, `search_audio`, `search_top`, `search_places` |
| Hashtags | `hashtag`, `hashtag_top`, `hashtag_recent`, `hashtag_reels` |
| Locations | `location`, `location_top`, `location_recent` |
| Audio | `audio_trending`, `audio`, `audio_medias` |
| Stories and highlights | `highlight`, `story`, `story_template`, `story_template_participants`, `story_template_stories` |
| Utility | `resolve_media`, `oembed`, `balance`, `health` |

Coming from HikerAPI? The
[migration guide](https://herascrape.com/docs/guides/hikerapi-migration?utm_source=pypi&utm_medium=readme&utm_campaign=herascrape) maps
each path to its herascrape equivalent.

## Disclaimer

herascrape is not affiliated with, authorized, maintained, or endorsed by
Instagram or Meta. Instagram is a trademark of Meta Platforms, Inc. You are
responsible for using the data in line with applicable law and Instagram's
terms.

## License

MIT
