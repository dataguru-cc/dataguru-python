# Instagram Post API: Python example

Get the details of a public Instagram post or reel: caption, hashtags, tagged users, media and engagement.

A working Python example for the DataGuru **Instagram Post API**, a Instagram scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/instagram-post/
- Documentation: https://dataguru.cc/documentation/instagram-post/
- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/post`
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
| `post_url` | string | yes | Public post or reel URL, e.g. https://www.instagram.com/p/SHORTCODE/ |

## Response

Top-level fields: `post`, `account`, `comments`, `comments_page_info`, `relatedPosts`, `alternateUrls`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "post": {
    "url": "https://www.instagram.com/p/Dg74rqNj37P/",
    "shortcode": "Dg74rqNj37P",
    "image": "https://scontent-iad3-2.cdninstagram.com/v/t51.82787-15/958370209_18679269298049152_7018205160297298275_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=1&ig_cache_key=NDA1MjA4MTU4MDYxNjY3OTExOQ%3D%3D.3-ccb7-5&ccb=7-5&_nc_sid=58cdad&efg=eyJ2ZW5jb2RlX3RhZyI6IkZFRUQueHBpZHIuMTQ0MC5zZHIucmVndWxhcl9waG90by5DMy5fMCJ9&_nc_ohc=AWsfij1OObwQ7kNvwGhKgJX&_nc_oc=Adr_yB5LGAfEnXx70qbIHf3exIkPdcTcM4JrT5qI3gj-qNcbvHnVSY4VWwPvhD6ECDw&_nc_zt=23&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_gid=-wmHH4iWCVoQn0OGnH3mag&_nc_ss=79789&_nc_ct=FQQlAhUKLDwVCBUCJQQAAAA&oh=00_AQV38moB9_rH8o-mCWfkGjwvGWeKCXiR-SsLmz655wrd6g&oe=6B26FAE8",
    "title": "NASA on Instagram: \"Expand your mind...\n\n...say, 3.2 light-years across? This nebula is nicknamed the Exposed Cranium because it looks like a brain inside a skull.\n\n#NASA #Nebula #Brain #Space\"",
    "caption": "Expand your mind...\n\n...say, 3.2 light-years across? This nebula is nicknamed the Exposed Cranium because it looks like a brain inside a skull.\n\n#NASA #Nebula #Brain #Space",
    "description": "273K likes, 1,037 comments - nasa on December 14, 2026: \"Expand your mind...\n\n...say, 3.2 light-years across? This nebula is nicknamed the Exposed Cranium because it looks like a brain inside a skull.\n\n#NASA #Nebula #Brain #Space\".",
    "mediaId": "4052081580616679119",
    "taken_at": 1797272101,
    "taken_at_iso": "2026-12-14T18:15:01.000Z",
    "like_count": 273087,
    "comment_count": 1037
  },
  "account": {
    "username": "nasa",
    "userId": "528817151",
    "profileUrl": "https://www.instagram.com/nasa/",
    "profilePic": "https://scontent-iad3-2.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBLhuwEsG5c225AAAAAAAADj9-wPbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=Cr0hv4fRlqAQ7kNvwFlBFPF&_nc_oc=AdoZtpc2-7AfKiYUsA8ltJDLJeuXOUcnyZdg28KolHQ8PkjipzsvYnet2obo7oFTCew&_nc_zt=24&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQWi0lk5h5aE3uTyLSdXU50ntWd-vpkCz6-Tjzb-q0H7_Q&oe=6B271A69"
  },
  "comments": [
    {
      "id": "17923122390470948",
      "text": "👏👏",
      "created_at": 1797340303,
      "created_at_iso": "2026-12-15T13:11:43.000Z",
      "like_count": 0,
      "parent_comment_id": null,
      "user": {
        "id": "51879004634",
        "username": "hbsgalaxis",
        "full_name": null,
        "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-19/945418584_18083206466732635_2613716771019531441_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=106&_nc_map=urlgen_bucketless&ig_cache_key=GFjxWThbgtmZlD5AALGkGSCOyUUkbmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=euTl0uW0sYMQ7kNvwF91YJ8&_nc_oc=AdqSjojmforJrLVAxlNdPaKaNgfQ8jVJBM_Xwva4oqL88PL3ZouA1AwTLgQhtjZqgpU&_nc_zt=24&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_gid=-wmHH4iWCVoQn0OGnH3mag&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQVbtvQwldoS-6JFEXnlWi3G3He39To-w-BbTn8IVQgYBA&oe=6B270E96",
        "is_verified": false
      }
    },
    {
      "id": "18150559180595876",
      "text": "A brain 3.2 light-years wide! Light itself would need more than three years just to cross from one side to the other. Slowest thinker in the galaxy 🧠✨",
      "created_at": 1797340269,
      "created_at_iso": "2026-12-15T13:11:09.000Z",
      "like_count": 0,
      "parent_comment_id": null,
      "user": {
        "id": "72998325733",
        "username": "unconventionalwisdom.hq",
        "full_name": null,
        "profile_pic_url": "https://scontent-iad3-2.cdninstagram.com/v/t51.82787-19/930797731_17898002907437734_8247188471965816265_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=105&_nc_map=urlgen_bucketless&ig_cache_key=GKPYejemmnyJI5Y-AMkVOEM45nNybmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy44MDAuQzMifQ%3D%3D&_nc_ohc=LTBV59Qxh9MQ7kNvwFeQHW6&_nc_oc=AdpEcMKdLC3ixaFD67AEEOXuMZDzZZGJz9EF76l6z3JRkggwtCWPW5PumI-cN-SozNw&_nc_zt=24&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_gid=-wmHH4iWCVoQn0OGnH3mag&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQWnKLnSbKVDXvG7Gx5ry_N72ED8hDa6UqBq3rhr6uiwoA&oe=6B270ED8",
        "is_verified": false
      }
    },
    {
      "id": "17898193011440072",
      "text": "Ce système fondé sur l'accumulation indécente et l'indifférence est pourri à la racine, car pendant qu'une poignée de milliardaires empile des fortunes record face à plus de huit milliards d'humains, des familles n'arrivent plus à finir le mois et des enfants paient le prix d'un mécanisme qui sacrifie le vivant, les aînés et la vérité sans frontières au profit des guerres et de l'opacité ; mais…",
      "created_at": 1797340095,
      "created_at_iso": "2026-12-15T13:08:15.000Z",
      "like_count": 0,
      "parent_comment_id": null,
      "user": {
        "id": "47045365812",
        "username": "pablotreizeofff",
        "full_name": null,
        "profile_pic_url": "https://scontent-iad3-2.cdninstagram.com/v/t51.2885-19/298019715_385011260390455_7400386298197788987_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=104&_nc_map=urlgen_bucketless&ig_cache_key=GINrwxE3-GhrKl4BADtJvxghdLNmbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy41ODMuQzMifQ%3D%3D&_nc_ohc=jjt49dxgXSgQ7kNvwHZ7clc&_nc_oc=AdqH8SmJIXzG1-mm_YMa6tDYv7Kx-MDqL4bjosPlTA5GGAQxpOD6DZHPKsdTZqCbupM&_nc_zt=24&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQVHFOC_aSy3CmLeLRHiaeo5tLgwYAbsqtzZnEi4sLwNjA&oe=6B2726F1",
        "is_verified": false
      }
    }
  ],
  "comments_page_info": {
    "end_cursor": "{\"is_server_cursor_inverse\":true,\"server_cursor\":\"AQHTXiq5w5ZAy38le4xV6xQNFSfczD5rVz6CYc4u0eFnGcawCrUvter5WvnMrgCQTVkW4Z-qbzGRMaC7YIXB7PhfkA\"}",
    "has_next_page": true,
    "has_previous_page": false,
    "start_cursor": null
  },
  "relatedPosts": [],
  "alternateUrls": [
    {
      "lang": "x-default",
      "url": "https://www.instagram.com/p/Dg74rqNj37P/"
    },
    {
      "lang": "en",
      "url": "https://www.instagram.com/p/Dg74rqNj37P/?hl=en"
    },
    {
      "lang": "fr",
      "url": "https://www.instagram.com/p/Dg74rqNj37P/?hl=fr"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Instagram Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/instagram/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.instagram.com/p/Dfc1mYxFevS/"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
