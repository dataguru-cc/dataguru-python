# X (Twitter) Profile API: Python example

Get a public X (Twitter) profile: name, handle, bio, followers, following, verified status, and profile picture.

A working Python example for the DataGuru **X (Twitter) Profile API**, a X (Twitter) scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/x-profile/
- Documentation: https://dataguru.cc/documentation/x-profile/
- Endpoint: `POST https://api.dataguru.cc/api/v1/x/profile`
- Price: $0.0025 per successful request ($2.50 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Public X profile URL or username, e.g. https://x.com/elonmusk |

## Response

Top-level fields: `username`, `full_name`, `biography`, `external_link`, `follower_count`, `following_count`, `total_post_count`, `account_category`, `verified_badge`, `profile_picture_hd_url`, `unique_id`, `nickname`, `total_heart_like_count`, `video_count`, `screen_name`, `location`, `join_date`, `verified_type`, `pinned_tweet_id`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "user_profile": {
    "username": "MrBeast",
    "full_name": "MrBeast",
    "biography": "I want to make the world a better place",
    "external_link": "",
    "follower_count": 35061271,
    "following_count": 2320,
    "total_post_count": 8095,
    "account_category": "Beast Industries",
    "verified_badge": true,
    "profile_picture_hd_url": "https://pbs.twimg.com/profile_images/2109534182598733824/lxdYUUP5_400x400.jpg",
    "unique_id": "2455740283",
    "nickname": "MrBeast",
    "total_heart_like_count": null,
    "video_count": null,
    "screen_name": "MrBeast",
    "location": "Follow me for a cookie",
    "join_date": "2014-04-21",
    "verified_type": "Blue",
    "pinned_tweet_id": ""
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "X (Twitter) Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/x/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://x.com/NASA"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
