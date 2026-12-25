# Reddit Post API: Python example

Scrape Reddit posts, subreddits, user profiles and listing pages with metrics, flairs, and metadata.

A working Python example for the DataGuru **Reddit Post API**, a Reddit scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/reddit-post/
- Documentation: https://dataguru.cc/documentation/reddit-post/
- Endpoint: `POST https://api.dataguru.cc/api/v1/reddit/post`
- Price: $0.0054 per successful request ($5.40 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of posts to return for listing/feed pages. Default: `10`. |
| `url` | string | yes | Reddit post, subreddit, or user profile URL / path (e.g. https://www.reddit.com/r/webdev/comments/1xaevy8/...) |

## Response

Top-level fields: `post_id`, `title`, `self_text_markdown`, `subreddit_name`, `author_username`, `upvote_score`, `upvote_ratio_pct`, `total_comments`, `url_link_domain`, `crosspost_count`, `post_flair`, `spoiler`, `nsfw`, `pinned_stickied`, `post_type`, `created_timestamp`, `post_url`, `content_url`, `subreddit_id`, `author_id`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "posts_and_subreddits": [
    {
      "post_id": "1ykzaip",
      "title": "Is the fireship channel getting paid to post fake benchmarks?",
      "self_text_markdown": "",
      "subreddit_name": "r/webdev",
      "author_username": "u/Distinct_Bowl8566",
      "upvote_score": 213,
      "upvote_ratio_pct": 85,
      "total_comments": 75,
      "url_link_domain": "reddit.com",
      "crosspost_count": 0,
      "post_flair": "Discussion",
      "spoiler": false,
      "nsfw": false,
      "pinned_stickied": true,
      "post_type": "gallery",
      "created_timestamp": "2026-12-14T21:54:13.931000+0000",
      "post_url": "https://www.reddit.com/r/webdev/comments/1ykzaip/is_the_fireship_channel_getting_paid_to_post_fake/",
      "content_url": "https://www.reddit.com/gallery/1ykzaip",
      "subreddit_id": "t5_2qs0q",
      "author_id": "t2_rlco5d4dd"
    },
    {
      "post_id": "1y7s8zm",
      "title": "The 2nd Google Result for \"PHP Obfuscator\" Injects Malware Into Your Code",
      "self_text_markdown": "",
      "subreddit_name": "r/webdev",
      "author_username": "u/tainvie",
      "upvote_score": 3154,
      "upvote_ratio_pct": 99,
      "total_comments": 221,
      "url_link_domain": "reddit.com",
      "crosspost_count": 0,
      "post_flair": "",
      "spoiler": false,
      "nsfw": false,
      "pinned_stickied": true,
      "post_type": "gallery",
      "created_timestamp": "2026-11-28T18:00:59.449000+0000",
      "post_url": "https://www.reddit.com/r/webdev/comments/1y7s8zm/the_2nd_google_result_for_php_obfuscator_injects/",
      "content_url": "https://www.reddit.com/gallery/1y7s8zm",
      "subreddit_id": "t5_2qs0q",
      "author_id": "t2_fh68tnqh"
    },
    {
      "post_id": "1yl3rlr",
      "title": "Should I continue with my degree",
      "self_text_markdown": "Im 25 in community college i wanted to be a programmer and decided on web dev should I still presue this industry with on the rise i dont know what else I want to do job wise nothing else really interests me",
      "subreddit_name": "r/webdev",
      "author_username": "u/Sea-Split-3996",
      "upvote_score": 35,
      "upvote_ratio_pct": 80,
      "total_comments": 61,
      "url_link_domain": "self.webdev",
      "crosspost_count": 0,
      "post_flair": "Discussion",
      "spoiler": false,
      "nsfw": false,
      "pinned_stickied": true,
      "post_type": "text",
      "created_timestamp": "2026-12-15T01:17:13.340000+0000",
      "post_url": "https://www.reddit.com/r/webdev/comments/1yl3rlr/should_i_continue_with_my_degree/",
      "content_url": "https://www.reddit.com/r/webdev/comments/1yl3rlr/should_i_continue_with_my_degree/",
      "subreddit_id": "t5_2qs0q",
      "author_id": "t2_v7lq9csl"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Reddit Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/reddit/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.reddit.com/r/webdev/"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
