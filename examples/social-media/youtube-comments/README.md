# YouTube Video Comments API: Python example

Extract top comments, author usernames, upvote counts, and replies from a YouTube video.

A working Python example for the DataGuru **YouTube Video Comments API**, a YouTube scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/youtube-comments/
- Documentation: https://dataguru.cc/documentation/youtube-comments/
- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/comments`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Number of comments to return Default: `20`. |
| `video_url` | string | yes | YouTube video URL |

## Response

Top-level fields: `comment_id`, `link`, `channel`, `published_date`, `text`, `likes`, `replies`, `replies_next_page_token`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "comments": [
    {
      "comment_id": "UgwW_cL1iucaVqoLCZV4AaABAg",
      "link": "https://www.youtube.com/watch?v=dQw4w9WgXcQ&lc=UgwW_cL1iucaVqoLCZV4AaABAg",
      "channel": {
        "id": "UCoy2vOg3H7b3xBJ4ApgqiNw",
        "handle": "@cal3819",
        "link": "https://www.youtube.com/@cal3819",
        "thumbnail": "https://yt3.ggpht.com/N2fVkwHDXMh3cTFmTROnSKyVKlofY3SDaX74aWglH4Kp7FKJKs3_qCF86EG3yMFB0mm2pyCZvQ=s88-c-k-c0x00ffffff-no-rj"
      },
      "published_date": "7 years ago",
      "text": "When they put ads so you can't rickroll anymore",
      "likes": "130K",
      "replies": "710",
      "replies_next_page_token": "Eg0SC2RRdzR3OVdnWGNRGAYygwEaUBIaVWd3V19jTDFpdWNhVnFvTENaVjRBYUFCQWciAggAKhhVQ3VBWEZrZ3N3MUw3eGFDZm5kNUpKT3cyC2RRdzR3OVdnWGNRQAFICoIBAggBQi9jb21tZW50LXJlcGxpZXMtaXRlbS1VZ3dXX2NMMWl1Y2FWcW9MQ1pWNEFhQUJBZw%3D%3D"
    },
    {
      "comment_id": "UgwPwTibxdgqCHZxktd4AaABAg",
      "link": "https://www.youtube.com/watch?v=dQw4w9WgXcQ&lc=UgwPwTibxdgqCHZxktd4AaABAg",
      "channel": {
        "id": "UCdi6tGxvFvTRGe-7dAn7m7w",
        "handle": "@bdr8823",
        "link": "https://www.youtube.com/@bdr8823",
        "thumbnail": "https://yt3.ggpht.com/ytc/AIdro_kcDoQJUNDkDzTrA5kaF5ADVujN-6UcDjMP2Kydtw=s88-c-k-c0x00ffffff-no-rj"
      },
      "published_date": "7 years ago",
      "text": "My algebra teacher said that this was a link to the test answers",
      "likes": "76K",
      "replies": "775",
      "replies_next_page_token": "Eg0SC2RRdzR3OVdnWGNRGAYygwEaUBIaVWd3UHdUaWJ4ZGdxQ0haeGt0ZDRBYUFCQWciAggAKhhVQ3VBWEZrZ3N3MUw3eGFDZm5kNUpKT3cyC2RRdzR3OVdnWGNRQAFICoIBAggBQi9jb21tZW50LXJlcGxpZXMtaXRlbS1VZ3dQd1RpYnhkZ3FDSFp4a3RkNEFhQUJBZw%3D%3D"
    },
    {
      "comment_id": "UgyyEqaBXOKgoi4cf7l4AaABAg",
      "link": "https://www.youtube.com/watch?v=dQw4w9WgXcQ&lc=UgyyEqaBXOKgoi4cf7l4AaABAg",
      "channel": {
        "id": "UCNRtoaGfHCLksAz2ofEAfgA",
        "handle": "@JetpackGamer456",
        "link": "https://www.youtube.com/@JetpackGamer456",
        "thumbnail": "https://yt3.ggpht.com/ytc/AIdro_nyhrpC59MDbvwlTlkeHmG6xvzXfJQdI4SBR7r8a5XLhJg=s88-c-k-c0x00ffffff-no-rj"
      },
      "published_date": "7 years ago (edited)",
      "text": "Ok let’s be honest here\nRick rolling is the one meme that will never die",
      "likes": "432K",
      "replies": "836",
      "replies_next_page_token": "Eg0SC2RRdzR3OVdnWGNRGAYygwEaUBIaVWd5eUVxYUJYT0tnb2k0Y2Y3bDRBYUFCQWciAggAKhhVQ3VBWEZrZ3N3MUw3eGFDZm5kNUpKT3cyC2RRdzR3OVdnWGNRQAFICoIBAggBQi9jb21tZW50LXJlcGxpZXMtaXRlbS1VZ3l5RXFhQlhPS2dvaTRjZjdsNEFhQUJBZw%3D%3D"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "YouTube Video Comments",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/youtube/comments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "limit": 10}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
