# TikTok Search API: Python example

Search TikTok for videos by keyword or hashtag with metrics, music details, and media URLs.

A working Python example for the DataGuru **TikTok Search API**, a TikTok scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tiktok-search/
- Documentation: https://dataguru.cc/documentation/tiktok-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/search`
- Price: $0.0059 per successful request ($5.90 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Number of video results to return. Default: `5`. |
| `query` | string | yes | Search keyword, hashtag or search URL (e.g. cooking or #cooking) |

## Response

Top-level fields: `query`, `search_url`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "tiktok_search": {
    "query": "cooking",
    "search_url": "https://www.tiktok.com/search?q=cooking",
    "total_results": 5,
    "results": [
      {
        "video_id": "7687169078343011606",
        "video_url": "https://www.tiktok.com/@cookingtales11/video/7687169078343011606",
        "description": "Try this mouthwatering Mutton pulao and thank me later 😌 Ingredients: 5 tbsp oil Mutton, cut into 1–1½ inch pieces 2 tbsp tomato purée 1 tbsp ginger-garlic paste 2 tomatoes 1 fried onion 5–6 cloves 2 bay leaves 2 cinnamon sticks ½ tbsp whole black pepper 2 black cardamoms 2½ glasses water 2 garlic bulbs 4–5 dried red chillies 1 tbsp black pepper powder 1 tbsp cumin powder 1 tbsp coriander powder…",
        "created_at": "2026-09-19T09:02:13.000Z",
        "music_id": "7216271283771329285",
        "music_title": "original sound",
        "music_author": "Towards Allah - إِلَى الله",
        "music_url": "https://v16m.tiktokcdn-us.com/aec01c34e1a0d5f2c49e374051e25525/6b21913b/video/tos/useast5/tos-useast5-v-27dcd7c799-tx/a1c1b295d4b1479f8114ce421de3531f/?a=1233&bti=ODszNWYuMDE6&&bt=125&ft=GSDrKInz7ThQp5CVXq8Zmo&mime_type=audio_mpeg&rc=anVseTk6ZjRvajMzNzU8M0BpanVseTk6ZjRvajMzNzU8M0AwbmFhcjRnZWZgLS1kMTZzYSMwbmFhcjRnZWZgLS1kMTZzcw%3D%3D&vvpl=1&l=202612151311323A10C966FFF9190D083A&btag=e00050000",
        "duration": 86,
        "cover_image_url": "https://p16-common-sign.tiktokcdn-us.com/tos-no1a-p-0037-no/o4AA6MiIEFgqJzrfkTikuHC2c5fXDEA8BCkRA6~tplv-tiktokx-origin.image?dr=9636&x-expires=1797512400&x-signature=D4NnyCKo5Nre6ft7kwcBoh6cf9A%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast5",
        "dynamic_cover_url": "https://p16-common-sign.tiktokcdn-us.com/tos-no1a-p-0037-no/o4AA6MiIEFgqJzrfkTikuHC2c5fXDEA8BCkRA6~tplv-tiktokx-origin.image?dr=9636&x-expires=1797512400&x-signature=D4NnyCKo5Nre6ft7kwcBoh6cf9A%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast5",
        "download_url": "https://v16-webapp-prime.us.tiktok.com/video/tos/no1a/tos-no1a-ve-0068-no/osHcqVdFQDeJAXUtTAIgTALnPTeXDoMOIR48je/?a=1988&bti=ODszNWYuMDE6&&bt=2030&ft=aEeq8qT0mIoPD12YaErS3wUdljAbMeF~O5&mime_type=video_mp4&rc=O2VpNzc0M2RkOmc6OGc0ZkBpM3k2ZHM5cmw3ZDMzbzczNUAtLTYuNjQ1XjQxMGNgLzEvYSNpaHFsMmRjbmthLS1kMTFzcw%3D%3D&expire=1797513154&l=202612151311323A10C966FFF9190D083A&ply_type=2&policy=2&signature=1cba94e373c6a06f1841c5f536c044bc&tk=tt_chain_token&btag=e00090000",
        "play_url": "https://v16-webapp-prime.us.tiktok.com/video/tos/no1a/tos-no1a-ve-0068-no/osHcqVdFQDeJAXUtTAIgTALnPTeXDoMOIR48je/?a=1988&bti=ODszNWYuMDE6&&bt=2030&ft=aEeq8qT0mIoPD12YaErS3wUdljAbMeF~O5&mime_type=video_mp4&rc=O2VpNzc0M2RkOmc6OGc0ZkBpM3k2ZHM5cmw3ZDMzbzczNUAtLTYuNjQ1XjQxMGNgLzEvYSNpaHFsMmRjbmthLS1kMTFzcw%3D%3D&expire=1797513154&l=202612151311323A10C966FFF9190D083A&ply_type=2&policy=2&signature=1cba94e373c6a06f1841c5f536c044bc&tk=tt_chain_token&btag=e00090000",
        "view_count": 13900000,
        "like_count": 721100,
        "comment_count": 3753,
        "share_count": 104900,
        "collect_save_count": 222697
      },
      {
        "video_id": "7711448337098083614",
        "video_url": "https://www.tiktok.com/@thezachchoi/video/7711448337098083614",
        "description": "Crispy Potato Nuggets 🥔✨ Prep Time: 15 mins | Cook Time: 20 mins | Servings: 3-4 INGREDIENTS Potato Nuggets 4 medium Yukon Gold potatoes, peeled and cut into even chunks 2 slices bread 3 tbsp cornstarch 1 1/2 tsp salt (split: 1 tsp for boiling water, 1/2 tsp for dough) 1 tsp pepper 1 tsp paprika 1 tsp garlic powder 1 tsp aromatic seasoning 1/2 tsp chili flakes Oil, for frying INSTRUCTIONS 1…",
        "created_at": "2026-11-23T19:18:23.000Z",
        "music_id": "7711448395809966878",
        "music_title": "original sound",
        "music_author": "Zach Choi",
        "music_url": "https://v16m.tiktokcdn-us.com/70c924856c7754eedf5fff64d2d17cad/6b219121/video/tos/useast8/tos-useast8-v-27dcd7-tx2/oowUSfJJdAHJDeAIAQ5ECABVIEBFIxhNrBGaAA/?a=1233&bti=ODszNWYuMDE6&&bt=125&ft=GSDrKInz7ThQp5CVXq8Zmo&mime_type=audio_mpeg&rc=ajMza3Y5cjM8ZjMzaTU8NEBpajMza3Y5cjM8ZjMzaTU8NEBocWlqMmQ0MC9hLS1kMTJzYSNocWlqMmQ0MC9hLS1kMTJzcw%3D%3D&vvpl=1&l=20261215131132CC62ACF51590B20CB5D5&btag=e00050000",
        "duration": 60,
        "cover_image_url": "https://p19-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/ooE8pFCjqDWkCVI3kA7oAJY5QfkfbNIEhxQfRE~tplv-tiktokx-origin.image?dr=9636&x-expires=1797512400&x-signature=DFGAzxU4xKSvdOkbkXmNP3GbvRM%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast5",
        "dynamic_cover_url": "https://p16-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/o4E5kWFIjIbAYqRfpIIBoVDWImeFEIfRCAg3kC~tplv-tiktokx-origin.image?dr=9636&x-expires=1797512400&x-signature=A7pmXSfhcq5TomhztGXAcosY5qs%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast5",
        "download_url": "https://v16-webapp-prime.us.tiktok.com/video/tos/useast8/tos-useast8-pve-0068-tx2/oobWsy3VMAkpQjYRAIFeCkqDffok5aREIIC8EE/?a=1988&bti=ODszNWYuMDE6&&bt=1692&ft=aEeq8qT0mIoPD12YaErS3wUpNHAbMeF~O5&mime_type=video_mp4&rc=ZjM5NzVpNWk1ZzU4NWg5M0BpM2xld245cnk7ZjMzaTczNEAxMzYyYjFiNjYxXy4zMmAxYSNjbS5qMmRzcS9hLS1kMTJzcw%3D%3D&expire=1797513153&l=20261215131132CC62ACF51590B20CB5D5&ply_type=2&policy=2&signature=09dfac32a186403672d73f9c806887f9&tk=tt_chain_token&btag=e00090000",
        "play_url": "https://v16-webapp-prime.us.tiktok.com/video/tos/useast8/tos-useast8-pve-0068-tx2/oobWsy3VMAkpQjYRAIFeCkqDffok5aREIIC8EE/?a=1988&bti=ODszNWYuMDE6&&bt=1692&ft=aEeq8qT0mIoPD12YaErS3wUpNHAbMeF~O5&mime_type=video_mp4&rc=ZjM5NzVpNWk1ZzU4NWg5M0BpM2xld245cnk7ZjMzaTczNEAxMzYyYjFiNjYxXy4zMmAxYSNjbS5qMmRzcS9hLS1kMTJzcw%3D%3D&expire=1797513153&l=20261215131132CC62ACF51590B20CB5D5&ply_type=2&policy=2&signature=09dfac32a186403672d73f9c806887f9&tk=tt_chain_token&btag=e00090000",
        "view_count": 19800000,
        "like_count": 1700000,
        "comment_count": 4652,
        "share_count": 182700,
        "collect_save_count": 513942
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TikTok Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tiktok/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "cooking"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
