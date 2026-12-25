# X (Twitter) Trends API: Python example

Get trending hashtags, topics, and discussions on X (Twitter) by country or worldwide.

A working Python example for the DataGuru **X (Twitter) Trends API**, a X (Twitter) scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/x-trends/
- Documentation: https://dataguru.cc/documentation/x-trends/
- Endpoint: `POST https://api.dataguru.cc/api/v1/x/trends`
- Price: $0.0165 per successful request ($16.50 per 1,000). New accounts get $1.00 of free credit.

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
| `include_tweets` | boolean | no | Whether to include sample tweets for the top trends. Default: `False`. |
| `limit` | integer | no | Maximum number of trending items to return (1-100). Default: `50`. |
| `location` | string | no | Country name, country code, or "worldwide" (e.g. us, uk, worldwide). Default: `worldwide`. |
| `tweets_limit` | integer | no | Number of sample tweets per trend if include_tweets is true (1-10). Default: `3`. |

## Response

Top-level fields: `location`, `location_slug`, `source_url`, `scraped_at`, `total_trends`, `total_hashtags`, `total_topics`, `top_hashtags`, `popular_topics`, `all_trends`, `longest_trending`, `new_trends`, `hourly_timeline`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "x_trends": {
    "location": "Worldwide",
    "location_slug": "worldwide",
    "source_url": "https://trends24.in/",
    "scraped_at": "2026-12-15T13:28:10Z",
    "total_trends": 50,
    "total_hashtags": 5,
    "total_topics": 45,
    "top_hashtags": [
      {
        "rank": 2,
        "name": "#虹ヶ咲",
        "type": "hashtag",
        "clean_name": "虹ヶ咲",
        "description": "yoman21a (@yoman21a_SSB) on X - Howl.Link",
        "post_url": "https://x.com/search?q=%23%E8%99%B9%E3%83%B6%E5%92%B2",
        "current_rank": 2,
        "peak_rank": 2,
        "hours_trending": 1,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "10823",
        "hashtag": "#虹ヶ咲",
        "overall_rank": 2
      },
      {
        "rank": 3,
        "name": "#ViVi国宝級イケメンランキング",
        "type": "hashtag",
        "clean_name": "ViVi国宝級イケメンランキング",
        "description": "ViVi国宝級イケメンランキング2026年下半期＜全順位＞を発表！NOW部門では山中柔太朗が殿堂入り！NEXT部門、ADULT部門の１位は？ - ViVi",
        "post_url": "https://x.com/search?q=%23ViVi%E5%9B%BD%E5%AE%9D%E7%B4%9A%E3%82%A4%E3%82%B1%E3%83%A1%E3%83%B3%E3%83%A9%E3%83%B3%E3%82%AD%E3%83%B3%E3%82%B0",
        "current_rank": 4,
        "peak_rank": 1,
        "hours_trending": 5,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "48465",
        "hashtag": "#ViVi国宝級イケメンランキング",
        "overall_rank": 4
      }
    ],
    "popular_topics": [
      {
        "rank": 1,
        "name": "GRABFOOD AND WILLIAMEST",
        "type": "topic",
        "clean_name": "GRABFOOD AND WILLIAMEST",
        "description": "House of Lowlights (@HouseLowlights) on X - Howl.Link",
        "post_url": "https://x.com/search?q=GRABFOOD%20AND%20WILLIAMEST",
        "current_rank": 3,
        "peak_rank": 1,
        "hours_trending": 3,
        "rank_change": "-2",
        "status": "FALLING",
        "tweet_count": null,
        "topic": "GRABFOOD AND WILLIAMEST",
        "overall_rank": 3
      },
      {
        "rank": 5,
        "name": "LENAMIU BLACK MAGIC SPELLBOUND",
        "type": "topic",
        "clean_name": "LENAMIU BLACK MAGIC SPELLBOUND",
        "description": "",
        "post_url": "https://x.com/search?q=LENAMIU%20BLACK%20MAGIC%20SPELLBOUND",
        "current_rank": 10,
        "peak_rank": 7,
        "hours_trending": 3,
        "rank_change": "-3",
        "status": "FALLING",
        "tweet_count": "36356",
        "topic": "LENAMIU BLACK MAGIC SPELLBOUND",
        "overall_rank": 10
      }
    ],
    "all_trends": [
      {
        "rank": 2,
        "name": "#虹ヶ咲",
        "type": "hashtag",
        "clean_name": "虹ヶ咲",
        "description": "yoman21a (@yoman21a_SSB) on X - Howl.Link",
        "post_url": "https://x.com/search?q=%23%E8%99%B9%E3%83%B6%E5%92%B2",
        "current_rank": 2,
        "peak_rank": 2,
        "hours_trending": 1,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "10823"
      },
      {
        "rank": 4,
        "name": "#ViVi国宝級イケメンランキング",
        "type": "hashtag",
        "clean_name": "ViVi国宝級イケメンランキング",
        "description": "ViVi国宝級イケメンランキング2026年下半期＜全順位＞を発表！NOW部門では山中柔太朗が殿堂入り！NEXT部門、ADULT部門の１位は？ - ViVi",
        "post_url": "https://x.com/search?q=%23ViVi%E5%9B%BD%E5%AE%9D%E7%B4%9A%E3%82%A4%E3%82%B1%E3%83%A1%E3%83%B3%E3%83%A9%E3%83%B3%E3%82%AD%E3%83%B3%E3%82%B0",
        "current_rank": 4,
        "peak_rank": 1,
        "hours_trending": 5,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "48465"
      }
    ],
    "longest_trending": [
      {
        "rank": 19,
        "name": "Pastor Bolaji",
        "type": "topic",
        "clean_name": "Pastor Bolaji",
        "description": "",
        "post_url": "https://x.com/search?q=Pastor%20Bolaji",
        "current_rank": 19,
        "peak_rank": 7,
        "hours_trending": 17,
        "rank_change": "-8",
        "status": "FALLING",
        "tweet_count": "120663"
      },
      {
        "rank": 4,
        "name": "#ViVi国宝級イケメンランキング",
        "type": "hashtag",
        "clean_name": "ViVi国宝級イケメンランキング",
        "description": "ViVi国宝級イケメンランキング2026年下半期＜全順位＞を発表！NOW部門では山中柔太朗が殿堂入り！NEXT部門、ADULT部門の１位は？ - ViVi",
        "post_url": "https://x.com/search?q=%23ViVi%E5%9B%BD%E5%AE%9D%E7%B4%9A%E3%82%A4%E3%82%B1%E3%83%A1%E3%83%B3%E3%83%A9%E3%83%B3%E3%82%AD%E3%83%B3%E3%82%B0",
        "current_rank": 4,
        "peak_rank": 1,
        "hours_trending": 5,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "48465"
      }
    ],
    "new_trends": [
      {
        "name": "#YesSirJASPERmv",
        "rank": 1,
        "type": "hashtag",
        "post_url": "https://x.com/search?q=%23YesSirJASPERmv"
      },
      {
        "name": "#虹ヶ咲",
        "rank": 2,
        "type": "hashtag",
        "post_url": "https://x.com/search?q=%23%E8%99%B9%E3%83%B6%E5%92%B2"
      }
    ],
    "hourly_timeline": [
      {
        "time": "Tue Dec 15 2026 12:42:25 GMT+0000 (Coordinated Universal Time)",
        "top_trends": [
          "#YesSirJASPERmv",
          "#虹ヶ咲",
          "GRABFOOD AND WILLIAMEST",
          "#ViVi国宝級イケメンランキング",
          "#ホロライブ0期生"
        ]
      },
      {
        "time": "Tue Dec 15 2026 11:52:24 GMT+0000 (Coordinated Universal Time)",
        "top_trends": [
          "GRABFOOD AND WILLIAMEST",
          "#バナナサンド",
          "#ネット流行語100",
          "#仰天ニュース",
          "#PixVerseV7"
        ]
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "X (Twitter) Trends",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/x/trends" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
