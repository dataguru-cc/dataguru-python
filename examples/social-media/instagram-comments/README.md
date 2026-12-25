# Instagram Comments API: Python example

Get the public comments on an Instagram post or reel.

A working Python example for the DataGuru **Instagram Comments API**, a Instagram scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/instagram-comments/
- Documentation: https://dataguru.cc/documentation/instagram-comments/
- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/comments`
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
| `max_comments` | integer | no | Maximum number of comments to return (1-500). Default: `50`. |
| `post_url` | string | yes | Public post or reel URL, e.g. https://www.instagram.com/p/SHORTCODE/ |

## Response

Top-level fields: `post`, `account`, `comments`, `comments_count`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "post": {
    "url": "https://www.instagram.com/p/DgqSvVqn29N/",
    "shortcode": "DgqSvVqn29N",
    "caption": "The Nancy Grace Roman Space Telescope’s first images are here! Scroll through to see these seven breathtaking images, starting with the Carina Nebula Complex, like never seen before.\n\nIn just nine hours, Roman was able to capture this billion-pixel image of the inside of our Milky Way galaxy.\n\nAlmost one million pixels from this image were adopted by you! You can now see which piece of Carina is…",
    "mediaId": "4047129633062088525",
    "like_count": 1399334,
    "comment_count": 6498,
    "media_type": 1,
    "taken_at": 1796675470,
    "taken_at_iso": "2026-12-07T20:31:10.000Z"
  },
  "account": {
    "username": "nasa",
    "userId": "528817151",
    "profileUrl": "https://www.instagram.com/nasa/",
    "profilePic": "https://scontent-lga3-3.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBLhuwEsG5c225AAAAAAAADj9-wPbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=Cr0hv4fRlqAQ7kNvwEUWZzT&_nc_oc=Adqhvx2WHLi8unZvF2UAHF6XiWIk0eSo-4KgGIVx0ENYm40DUBZspARearWg87UHqPM&_nc_zt=24&_nc_ht=scontent-lga3-3.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQUXmZMd3Rk7eqKQlYzDS5iBzcuqYCQsVm3ZktFeupH1zg&oe=6B271A69",
    "is_verified": true
  },
  "comments": [
    {
      "id": "18147982648719838",
      "text": "😮😮",
      "created_at": 1797339667,
      "created_at_iso": "2026-12-15T13:01:07.000Z",
      "like_count": 0,
      "reply_count": null,
      "parent_comment_id": null,
      "user": {
        "id": "9782762529",
        "username": "marwanchamma123",
        "full_name": null,
        "profile_pic_url": "https://scontent-lga3-1.cdninstagram.com/v/t51.82787-19/903005773_18238063690322530_38109494679181930_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=101&_nc_map=urlgen_bucketless&ig_cache_key=GE3G0jViEqcbbMtAAGoa7CxiZIcAbmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=bQZtrjeiG2IQ7kNvwFVATE8&_nc_oc=AdrbMa_0-p0DZaBVOBBlYOpeXwuwY_nk0Hasos-Ev25Nd1SjrzRUOxLJwY0-nwBK5Gg&_nc_zt=24&_nc_ht=scontent-lga3-1.cdninstagram.com&_nc_gid=RttxEVRiAQe66Vo1kZCa6g&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQXBu4Sdt6earI9G5erWfP1ei0MNZXiXO7wb7taxz0-G3w&oe=6B26FEA3",
        "is_verified": false
      }
    },
    {
      "id": "18120400456955046",
      "text": "Somos poeira de estrela 😍",
      "created_at": 1797339403,
      "created_at_iso": "2026-12-15T12:56:43.000Z",
      "like_count": 0,
      "reply_count": null,
      "parent_comment_id": null,
      "user": {
        "id": "395012501",
        "username": "enya.xavier",
        "full_name": null,
        "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/v/t51.82787-19/686255627_18585662491004502_7675484240731084030_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=111&_nc_map=urlgen_bucketless&ig_cache_key=GAtu5yhWDrHCjwdCAP6U4h9AzIRqbmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy44MjguQzMifQ%3D%3D&_nc_ohc=WpATGyyxEYYQ7kNvwFKSlUh&_nc_oc=Adp0KXPne_pvsPqePvt0Aq6Mmi8rqw9lGwwc6tj7IHHM22CvuGJhx5QZaimNPcvuKgg&_nc_zt=24&_nc_ht=scontent-lga3-2.cdninstagram.com&_nc_gid=RttxEVRiAQe66Vo1kZCa6g&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQWueM28iX0GG6dvrJFoonTBq9uKvQw5usJzlXHmjMbf3g&oe=6B271AA0",
        "is_verified": false
      }
    },
    {
      "id": "17956722069345085",
      "text": "I need some wallpaper featuring that! 🌌✨",
      "created_at": 1797339374,
      "created_at_iso": "2026-12-15T12:56:14.000Z",
      "like_count": 0,
      "reply_count": null,
      "parent_comment_id": null,
      "user": {
        "id": "15545790062",
        "username": "sylvkrt",
        "full_name": null,
        "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/v/t51.2885-19/140818170_223362689335367_8771369355640049686_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=101&_nc_map=urlgen_bucketless&ig_cache_key=GPq2ZAhHAMGtJcsAABYQrMz0Kbp5bkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy42MTguQzMifQ%3D%3D&_nc_ohc=fiobA146BosQ7kNvwFjiHwK&_nc_oc=Adr3YRlfaN2r5M2c7KLgAPFUcWq-EXyJqW6-xigQ4jqKExlOuESafhq8_JhKmzPMbDA&_nc_zt=24&_nc_ht=scontent-lga3-3.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQXyzwdLefnFkOEAuE6EWc39RCIyv5VPpnsu2zLRF8_fZA&oe=6B26F685",
        "is_verified": false
      }
    }
  ],
  "comments_count": 11,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Instagram Comments",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/instagram/comments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.instagram.com/p/Dfc1mYxFevS/"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
