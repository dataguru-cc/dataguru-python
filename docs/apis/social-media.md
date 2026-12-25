# Social Media APIs

Python examples for DataGuru's social media APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## Discord Server Details API

Scrape Discord server metadata, member counts, online users, description, and invite info.

- API page: [https://dataguru.cc/apis/discord-server/](https://dataguru.cc/apis/discord-server/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/discord/server`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/social-media/discord-server](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/discord-server)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "discord-server",
            target="midjourney",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Discord server invite code, invite URL, or server vanity URL (e.g. midjourney) |

## Discord Server Search API

Search public Discord servers and communities by keyword.

- API page: [https://dataguru.cc/apis/discord-search/](https://dataguru.cc/apis/discord-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/discord/search`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/social-media/discord-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/discord-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "discord-search",
            query="gaming",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Max number of servers to return Default: `25`. |
| `query` | string | yes | Search term or community keyword, e.g. gaming |

## Instagram Comments API

Get the public comments on an Instagram post or reel.

- API page: [https://dataguru.cc/apis/instagram-comments/](https://dataguru.cc/apis/instagram-comments/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/comments`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/social-media/instagram-comments](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/instagram-comments)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "instagram-comments",
            post_url="https://www.instagram.com/p/Dfc1mYxFevS/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `max_comments` | integer | no | Maximum number of comments to return (1-500). Default: `50`. |
| `post_url` | string | yes | Public post or reel URL, e.g. https://www.instagram.com/p/SHORTCODE/ |

## Instagram Post API

Get the details of a public Instagram post or reel: caption, hashtags, tagged users, media and engagement.

- API page: [https://dataguru.cc/apis/instagram-post/](https://dataguru.cc/apis/instagram-post/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/post`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/social-media/instagram-post](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/instagram-post)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "instagram-post",
            post_url="https://www.instagram.com/p/Dfc1mYxFevS/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `post_url` | string | yes | Public post or reel URL, e.g. https://www.instagram.com/p/SHORTCODE/ |

## Instagram Profile API

Get a public Instagram profile: name, bio, link, follower and following counts and more.

- API page: [https://dataguru.cc/apis/instagram-profile/](https://dataguru.cc/apis/instagram-profile/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/profile`
- Price: $0.0011 per successful request ($1.10 per 1,000)
- Example: [examples/social-media/instagram-profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/instagram-profile)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "instagram-profile",
            profile_url="https://www.instagram.com/nasa/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Public profile URL, e.g. https://www.instagram.com/nasa/ |

## Kick Category Directory API

Scrape top live channels, viewer counts, and tags for a specific category on Kick.

- API page: [https://dataguru.cc/apis/kick-category/](https://dataguru.cc/apis/kick-category/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/category`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/social-media/kick-category](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/kick-category)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "kick-category",
            category_slug="grand-theft-auto-v",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category_slug` | string | yes | Category slug as in URL, e.g. grand-theft-auto-v, just-chatting |

## Kick Stream Details API

Scrape live stream status, current viewer count, stream title, category, and playback details on Kick.

- API page: [https://dataguru.cc/apis/kick-stream/](https://dataguru.cc/apis/kick-stream/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/stream`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/social-media/kick-stream](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/kick-stream)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("kick-stream")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `username` | string | no | Kick channel username or omit to browse top active streams |

## Kick Streamer Profile API

Scrape Kick streamer profile including bio, follower count, verified badge, avatar, and social links.

- API page: [https://dataguru.cc/apis/kick-profile/](https://dataguru.cc/apis/kick-profile/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/profile`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/social-media/kick-profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/kick-profile)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "kick-profile",
            username="xqc",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `username` | string | yes | Kick channel username or URL, e.g. xqc |

## Reddit Comments API

Scrape complete nested comment trees and replies from a Reddit post or discussion thread.

- API page: [https://dataguru.cc/apis/reddit-comments/](https://dataguru.cc/apis/reddit-comments/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/reddit/comments`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/social-media/reddit-comments](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/reddit-comments)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "reddit-comments",
            url="https://www.reddit.com/r/webdev/comments/1xz4eyx/does_anyone_else_look_back_so_fondly_on_the_days/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of root comment threads to extract. Default: `10`. |
| `url` | string | yes | Reddit post URL (e.g. https://www.reddit.com/r/webdev/comments/1xaevy8/...) |

## Reddit Post API

Scrape Reddit posts, subreddits, user profiles and listing pages with metrics, flairs, and metadata.

- API page: [https://dataguru.cc/apis/reddit-post/](https://dataguru.cc/apis/reddit-post/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/reddit/post`
- Price: $0.0054 per successful request ($5.40 per 1,000)
- Example: [examples/social-media/reddit-post](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/reddit-post)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "reddit-post",
            url="https://www.reddit.com/r/webdev/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of posts to return for listing/feed pages. Default: `10`. |
| `url` | string | yes | Reddit post, subreddit, or user profile URL / path (e.g. https://www.reddit.com/r/webdev/comments/1xaevy8/...) |

## TikTok Post API

Get details of a public TikTok post/video: caption, creator, video download links, music, views, likes, shares and bookmarks.

- API page: [https://dataguru.cc/apis/tiktok-post/](https://dataguru.cc/apis/tiktok-post/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/post`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/social-media/tiktok-post](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/tiktok-post)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "tiktok-post",
            post_url="https://www.tiktok.com/@khaby.lame/video/7681719358225239326",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `post_url` | string | yes | Public TikTok post or video URL, e.g. https://www.tiktok.com/@tiktok/video/7299103344556677 |

## TikTok Profile API

Get a public TikTok profile: username, name, bio, follower and following counts, likes, verification, stats and profile photo.

- API page: [https://dataguru.cc/apis/tiktok-profile/](https://dataguru.cc/apis/tiktok-profile/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/profile`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/social-media/tiktok-profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/tiktok-profile)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "tiktok-profile",
            profile_url="https://www.tiktok.com/@tiktok",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Public TikTok profile URL or username, e.g. https://www.tiktok.com/@tiktok |

## TikTok Search API

Search TikTok for videos by keyword or hashtag with metrics, music details, and media URLs.

- API page: [https://dataguru.cc/apis/tiktok-search/](https://dataguru.cc/apis/tiktok-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/search`
- Price: $0.0059 per successful request ($5.90 per 1,000)
- Example: [examples/social-media/tiktok-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/tiktok-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "tiktok-search",
            query="cooking",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Number of video results to return. Default: `5`. |
| `query` | string | yes | Search keyword, hashtag or search URL (e.g. cooking or #cooking) |

## Twitch Channel Profile API

Scrape Twitch streamer channel info, follower count, bio, social links, and broadcaster status.

- API page: [https://dataguru.cc/apis/twitch-profile/](https://dataguru.cc/apis/twitch-profile/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/profile`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/social-media/twitch-profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/twitch-profile)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "twitch-profile",
            username="ninja",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `username` | string | yes | Twitch channel username or URL, e.g. ninja |

## Twitch Game Category API

Scrape active streams, viewers, and channels for a Twitch game or category.

- API page: [https://dataguru.cc/apis/twitch-category/](https://dataguru.cc/apis/twitch-category/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/category`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/social-media/twitch-category](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/twitch-category)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "twitch-category",
            category_slug="counter-strike",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category_slug` | string | yes | Game or category name/slug, e.g. counter-strike, just-chatting |

## Twitch Live Stream API

Scrape live stream status, stream title, game/category, viewer count, and uptime on Twitch.

- API page: [https://dataguru.cc/apis/twitch-stream/](https://dataguru.cc/apis/twitch-stream/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/stream`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/social-media/twitch-stream](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/twitch-stream)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("twitch-stream")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `username` | string | no | Twitch username or omit to browse top active streams |

## X (Twitter) Profile API

Get a public X (Twitter) profile: name, handle, bio, followers, following, verified status, and profile picture.

- API page: [https://dataguru.cc/apis/x-profile/](https://dataguru.cc/apis/x-profile/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/x/profile`
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Example: [examples/social-media/x-profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/x-profile)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "x-profile",
            profile_url="https://x.com/NASA",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Public X profile URL or username, e.g. https://x.com/elonmusk |

## X (Twitter) Search API

Search X (Twitter) posts and accounts by keyword or query.

- API page: [https://dataguru.cc/apis/x-search/](https://dataguru.cc/apis/x-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/x/search`
- Price: $0.0028 per request ($2.80 per 1,000)
- Example: [examples/social-media/x-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/x-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "x-search",
            query="openai",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (1-50). Default: `5`. |
| `query` | string | yes | Search query or topic, e.g. "openai" or "AI". |

## X (Twitter) Trends API

Get trending hashtags, topics, and discussions on X (Twitter) by country or worldwide.

- API page: [https://dataguru.cc/apis/x-trends/](https://dataguru.cc/apis/x-trends/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/x/trends`
- Price: $0.0165 per successful request ($16.50 per 1,000)
- Example: [examples/social-media/x-trends](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/x-trends)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("x-trends")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `include_tweets` | boolean | no | Whether to include sample tweets for the top trends. Default: `False`. |
| `limit` | integer | no | Maximum number of trending items to return (1-100). Default: `50`. |
| `location` | string | no | Country name, country code, or "worldwide" (e.g. us, uk, worldwide). Default: `worldwide`. |
| `tweets_limit` | integer | no | Number of sample tweets per trend if include_tweets is true (1-10). Default: `3`. |

## YouTube Channel Details API

Scrape YouTube channel metadata, subscriber count, total video count, description, and links.

- API page: [https://dataguru.cc/apis/youtube-channel/](https://dataguru.cc/apis/youtube-channel/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/channel`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/social-media/youtube-channel](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/youtube-channel)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "youtube-channel",
            target="@MrBeast",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | YouTube channel URL or @handle |

## YouTube Video Comments API

Extract top comments, author usernames, upvote counts, and replies from a YouTube video.

- API page: [https://dataguru.cc/apis/youtube-comments/](https://dataguru.cc/apis/youtube-comments/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/comments`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/social-media/youtube-comments](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/youtube-comments)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "youtube-comments",
            video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Number of comments to return Default: `20`. |
| `video_url` | string | yes | YouTube video URL |

## YouTube Video Details API

Extract YouTube video details, views, likes, publication date, description, and tags.

- API page: [https://dataguru.cc/apis/youtube-video/](https://dataguru.cc/apis/youtube-video/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/video`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/social-media/youtube-video](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/youtube-video)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "youtube-video",
            target="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | YouTube video URL or video ID |
