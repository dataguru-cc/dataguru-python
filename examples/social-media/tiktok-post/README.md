# TikTok Post API: Python example

Get details of a public TikTok post/video: caption, creator, video download links, music, views, likes, shares and bookmarks.

A working Python example for the DataGuru **TikTok Post API**, a TikTok scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tiktok-post/
- Documentation: https://dataguru.cc/documentation/tiktok-post/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/post`
- Price: $0.0009 per successful request ($0.90 per 1,000). New accounts get $1.00 of free credit.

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
| `post_url` | string | yes | Public TikTok post or video URL, e.g. https://www.tiktok.com/@tiktok/video/7299103344556677 |

## Response

Top-level fields: `id`, `canonical_url`, `description`, `created_at`, `created_at_unix`, `schedule_time`, `location_created`, `index_enabled`, `text_language`, `is_advertisement`, `is_ai_generated_content`, `ai_generated_content_description`, `secret`, `private_item`, `for_friend`, `original_item`, `official_item`, `take_down`, `digged`, `collected`, `duet_enabled`, `stitch_enabled`, `item_comment_status`, `backend_type`, `content_desc`, `is_content_classified`, `content_classification_reason`, `stats`, `author`, `videos_and_audio`, `video`, `music`, `repost`, `hashtags`, `mentions`, `stickers_on_item`, `effect_stickers`, `anchors`, `warn_info`, `app_context`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": "7681719358225239326",
  "canonical_url": "https://www.tiktok.com/@khaby.lame/video/7681719358225239326",
  "description": "Well… that didn’t go as planned #learnfromkhaby #comedy ",
  "created_at": "2026-09-04T16:34:44.000Z",
  "created_at_unix": 1788539684,
  "schedule_time": null,
  "location_created": "US",
  "index_enabled": true,
  "text_language": "en",
  "is_advertisement": false,
  "is_ai_generated_content": false,
  "ai_generated_content_description": null,
  "secret": false,
  "private_item": false,
  "for_friend": false,
  "original_item": false,
  "official_item": false,
  "take_down": 0,
  "digged": false,
  "collected": false,
  "duet_enabled": true,
  "stitch_enabled": true,
  "item_comment_status": 0,
  "backend_type": null,
  "content_desc": "",
  "is_content_classified": false,
  "content_classification_reason": null,
  "stats": {
    "likes": 2400000,
    "comments": 33800,
    "shares": 43000,
    "plays": 21300000,
    "bookmarks": 110046,
    "reposts": 0
  },
  "author": {
    "id": "127905465618821121",
    "username": "khaby.lame",
    "nickname": "Khabane lame",
    "signature": "Alhamdulillah 🙏🏿\n\n If u wanna laugh u r in the right place😎",
    "avatar": "https://p16-common-sign.tiktokcdn-us.com/tos-useast8-avt-0068-tx2/08987e23b94057953fd4f1738694bf5f~tplv-tiktokx-cropcenter:100:100.jpeg?dr=9640&refresh_token=85e2b38f&x-expires=1797512400&x-signature=Zmn1zwhUyd1Q1JbzayKSKBZapSY%3D&t=4d5b0474&ps=13740610&shp=a5d48078&shcp=f20df69d&idc=useast5",
    "verified": true,
    "secret": false,
    "private_account": false,
    "open_favorite": false,
    "comment_setting": 0,
    "duet_setting": 0,
    "stitch_setting": 0,
    "room_id": null,
    "unique_id_modify_time": 0,
    "nickname_modify_time": 0,
    "created_at": "2016-08-10T22:02:34.000Z",
    "created_at_unix": 1470866554,
    "stats": {
      "followers": 163000000,
      "following": 82,
      "likes": -1594967296,
      "videos": 1363,
      "digg_count": 6752,
      "friends": 0
    }
  },
  "videos_and_audio": {
    "video_id": "7681719358225239326",
    "video_url": "https://www.tiktok.com/@khaby.lame/video/7681719358225239326",
    "music_id": "7681719448159619870",
    "music_title": "original sound",
    "music_author": "Khabane lame",
    "music_url": "https://v16m.tiktokcdn-us.com/526b5b803821ee6316465e47008d7d9d/6b2190f8/video/tos/useast8/tos-useast8-v-27dcd7-tx2/oQEaap8Aiv8irZBEA3vGRClCzAoRAJuzaytAV/?a=1233&bti=ODszNWYuMDE6&&bt=125&ft=GSDrKInz7ThG-5CVXq8Zmo&mime_type=audio_mpeg&rc=Mzt4dnE5cjxpZDMzaTU8NEBpMzt4dnE5cjxpZDMzaTU8NEAwb3E1MmRrM2FhLS1kMTJzYSMwb3E1MmRrM2FhLS1kMTJzcw%3D%3D&vvpl=1&l=202612151311041D45AD540D34480AEF07&btag=e00048000",
    "duration": 48,
    "cover_image_url": "https://p19-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/ocklIYFbAlVjfsD1EADAQMmzRZqA5CEEAvEcfg~tplv-tiktokx-origin.image?dr=9636&x-expires=1797512400&x-signature=FnESH5H0LKXVEiy0PDXD%2BkQrcWs%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast5",
    "dynamic_cover_url": "https://p16-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/ocklIYFbAlVjfsD1EADAQMmzRZqA5CEEAvEcfg~tplv-tiktokx-origin.image?dr=9636&x-expires=1797512400&x-signature=AvEkjzDT6zb%2F0D6I9QaA9SxtUps%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast5",
    "download_url": "https://v16-webapp-prime.us.tiktok.com/video/tos/useast8/tos-useast8-ve-0068c003-tx2/o4qkVDaF1BfIvAFRtE3EBzYQGmEJAOfGDK8DEP/?a=1988&bti=ODszNWYuMDE6&&bt=1104&ft=aEeq8qT0mIoPD12ImErS3wUbvLAbMeF~O5&mime_type=video_mp4&rc=PGk4OjQ3ZGc2MzdmNTY6OEBpanltO3A5cmdpZDMzaTczNEA0YDZfY2MyNi4xLTUxMDQyYSM0azFlMmRjMmFhLS1kMTJzcw%3D%3D&expire=1797513112&l=202612151311041D45AD540D34480AEF07&ply_type=2&policy=2&signature=c3c04d34aafb693b74c847f2b0cecaaf&tk=tt_chain_token&btag=e00088000",
    "play_url": "https://v16-webapp-prime.us.tiktok.com/video/tos/useast8/tos-useast8-ve-0068c001-tx2/ooEBHqvBF3KEEjFRmfEQQ1AVJ8AfP1taPqmIzD/?a=1988&bti=ODszNWYuMDE6&&bt=1219&ft=aEeq8qT0mIoPD12ImErS3wUbvLAbMeF~O5&mime_type=video_mp4&rc=ZGZmPDhpZ2U3aTgzMzhoNkBpanltO3A5cmdpZDMzaTczNEAtNS1iNF41X2AxL2MxXi1gYSM0azFlMmRjMmFhLS1kMTJzcw%3D%3D&expire=1797513112&l=202612151311041D45AD540D34480AEF07&ply_type=2&policy=2&signature=fdcf39ea2e0911527e47e83413e24be3&tk=tt_chain_token&btag=e00088000"
  },
  "video": {
    "id": "7681719358225239326",
    "height": 1280,
    "width": 720,
    "duration": 48,
    "ratio": "720p",
    "cover": "https://p19-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/ocklIYFbAlVjfsD1EADAQMmzRZqA5CEEAvEcfg~tplv-tiktokx-origin.image?dr=9636&x-expires=1797512400&x-signature=FnESH5H0LKXVEiy0PDXD%2BkQrcWs%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast5",
    "origin_cover": "https://p16-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/oUSk82IQQQAqrYaeC5LU1gkvekVTfRAKGFeGDa~tplv-tiktokx-origin.image?dr=9636&x-expires=1797512400&x-signature=0SIr16tD92yWWEzvT0aLEt6%2FAmo%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast5",
    "dynamic_cover": "https://p16-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/ocklIYFbAlVjfsD1EADAQMmzRZqA5CEEAvEcfg~tplv-tiktokx-origin.image?dr=9636&x-expires=1797512400&x-signature=AvEkjzDT6zb%2F0D6I9QaA9SxtUps%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast5",
    "play_url": "https://v16-webapp-prime.us.tiktok.com/video/tos/useast8/tos-useast8-ve-0068c001-tx2/ooEBHqvBF3KEEjFRmfEQQ1AVJ8AfP1taPqmIzD/?a=1988&bti=ODszNWYuMDE6&&bt=1219&ft=aEeq8qT0mIoPD12ImErS3wUbvLAbMeF~O5&mime_type=video_mp4&rc=ZGZmPDhpZ2U3aTgzMzhoNkBpanltO3A5cmdpZDMzaTczNEAtNS1iNF41X2AxL2MxXi1gYSM0azFlMmRjMmFhLS1kMTJzcw%3D%3D&expire=1797513112&l=202612151311041D45AD540D34480AEF07&ply_type=2&policy=2&signature=fdcf39ea2e0911527e47e83413e24be3&tk=tt_chain_token&btag=e00088000",
    "download_url": "https://v16-webapp-prime.us.tiktok.com/video/tos/useast8/tos-useast8-ve-0068c003-tx2/o4qkVDaF1BfIvAFRtE3EBzYQGmEJAOfGDK8DEP/?a=1988&bti=ODszNWYuMDE6&&bt=1104&ft=aEeq8qT0mIoPD12ImErS3wUbvLAbMeF~O5&mime_type=video_mp4&rc=PGk4OjQ3ZGc2MzdmNTY6OEBpanltO3A5cmdpZDMzaTczNEA0YDZfY2MyNi4xLTUxMDQyYSM0azFlMmRjMmFhLS1kMTJzcw%3D%3D&expire=1797513112&l=202612151311041D45AD540D34480AEF07&ply_type=2&policy=2&signature=c3c04d34aafb693b74c847f2b0cecaaf&tk=tt_chain_token&btag=e00088000",
    "format": "mp4",
    "bitrate": 1248566,
    "codec_type": "h264",
    "definition": "720p",
    "volume_info": {
      "loudness": -23.5,
      "peak": 0.42658
    }
  },
  "music": {
    "id": "7681719448159619870",
    "title": "original sound",
    "author": "Khabane lame",
    "album": "",
    "duration": 48,
    "cover": "https://p16-common-sign.tiktokcdn-us.com/tos-useast8-avt-0068-tx2/08987e23b94057953fd4f1738694bf5f~tplv-tiktokx-cropcenter:1080:1080.jpeg?dr=9640&refresh_token=b450251f&x-expires=1797512400&x-signature=XB0ryvZNsUfyvrsiz7%2FXSH%2FhmZI%3D&t=4d5b0474&ps=13740610&shp=a5d48078&shcp=81f88b70&idc=useast5",
    "play_url": "https://v16m.tiktokcdn-us.com/526b5b803821ee6316465e47008d7d9d/6b2190f8/video/tos/useast8/tos-useast8-v-27dcd7-tx2/oQEaap8Aiv8irZBEA3vGRClCzAoRAJuzaytAV/?a=1233&bti=ODszNWYuMDE6&&bt=125&ft=GSDrKInz7ThG-5CVXq8Zmo&mime_type=audio_mpeg&rc=Mzt4dnE5cjxpZDMzaTU8NEBpMzt4dnE5cjxpZDMzaTU8NEAwb3E1MmRrM2FhLS1kMTJzYSMwb3E1MmRrM2FhLS1kMTJzcw%3D%3D&vvpl=1&l=202612151311041D45AD540D34480AEF07&btag=e00048000",
    "original": true,
    "precise_duration": {
      "precise_duration": 48.69219,
      "precise_shoot_duration": 48.69219,
      "precise_audition_duration": 48.69219,
      "precise_video_duration": 48.69219
    }
  },
  "repost": {
    "can_repost": true
  },
  "hashtags": [
    {
      "id": "1697657584273413",
      "title": "learnfromkhaby",
      "url": "https://www.tiktok.com/tag/learnfromkhaby"
    },
    {
      "id": "1606334392378370",
      "title": "comedy",
      "url": "https://www.tiktok.com/tag/comedy"
    }
  ],
  "mentions": [],
  "stickers_on_item": [],
  "effect_stickers": [],
  "anchors": [],
  "warn_info": [],
  "app_context": {
    "language": "en",
    "region": "US",
    "request_id": "17973402640952902439",
    "cluster_region": "TTP"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TikTok Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tiktok/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.tiktok.com/@khaby.lame/video/7681719358225239326"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
