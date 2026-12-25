# Instagram Profile API: Python example

Get a public Instagram profile: name, bio, link, follower and following counts and more.

A working Python example for the DataGuru **Instagram Profile API**, a Instagram scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/instagram-profile/
- Documentation: https://dataguru.cc/documentation/instagram-profile/
- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/profile`
- Price: $0.0011 per successful request ($1.10 per 1,000). New accounts get $1.00 of free credit.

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
| `profile_url` | string | yes | Public profile URL, e.g. https://www.instagram.com/nasa/ |

## Response

Top-level fields: `username`, `profile_id`, `full_name`, `bio`, `followers_count`, `following_count`, `bio_links`, `profile_pic_url`, `profile_pic_url_hd`, `is_private`, `is_verified`, `is_business_account`, `is_professional_account`, `is_supervision_enabled`, `is_supervised_by_viewer`, `is_supervised_user`, `is_joined_recently`, `business_email`, `business_phone_number`, `business_category_name`, `overall_category_name`, `category_enum`, `category_name`, `pinned_channels_list_count`, `highlight_reel_count`, `video_timeline`, `related_profiles`, `owner_to_timeline_media`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "is_business_account": null,
  "is_professional_account": null,
  "is_supervision_enabled": null,
  "is_supervised_by_viewer": null,
  "is_supervised_user": null,
  "is_joined_recently": null,
  "business_email": null,
  "business_phone_number": null,
  "business_category_name": null,
  "overall_category_name": null,
  "category_enum": null,
  "category_name": null,
  "pinned_channels_list_count": null,
  "highlight_reel_count": null,
  "username": "nasa",
  "profile_id": "528817151",
  "full_name": "NASA",
  "bio": "Making the seemingly impossible, possible. ✨",
  "followers_count": 104324819,
  "following_count": 92,
  "bio_links": [
    {
      "image_url": "",
      "is_pinned": false,
      "link_id": "17920263086752176",
      "link_type": "external",
      "lynx_url": "https://l.instagram.com/?u=https%3A%2F%2Fwww.nasa.gov%2F&e=AUBf76AxnM7A_9Gg1qVHLmA22lvlRaK41xVHBJSsxOn03xedi9AXaC5YfgcN-_PjIF2wx8y_dSO-X25GEzchF_MHKilfO4mNUcQjeBgOiIzNWELMHgZILra9nGb0ppHvUAWERGvl7UJhROyfPyitqA",
      "media_accent_color_hex": "",
      "media_type": "none",
      "title": "NASA.gov Homepage",
      "url": "https://www.nasa.gov",
      "creation_source": "NONE"
    },
    {
      "image_url": "",
      "is_pinned": false,
      "link_id": "1034821412909488",
      "link_type": "external",
      "lynx_url": "https://l.instagram.com/?u=https%3A%2F%2Fscience.nasa.gov%2Ffeature%2Fartemis-ii-preliminary-lunar-science-report%2F&e=AUD3giQ6s21CzbK33t9cvepPTUyqEcvCGkoCkMrbIpTJ56oF7SQt-SwNmltC8u5vhqIaP8ybhWEyB-68d6o7jOl7yu35-HBaCqApKcMj-Z0o6XBUYw660oM-vb4b913HZnmxAJODlDusqgfTonI-bg",
      "media_accent_color_hex": "",
      "media_type": "none",
      "title": "Artemis II Preliminary Lunar Science Report",
      "url": "https://science.nasa.gov/feature/artemis-ii-preliminary-lunar-science-report/",
      "creation_source": "NONE"
    },
    {
      "image_url": "",
      "is_pinned": false,
      "link_id": "1914502332860485",
      "link_type": "external",
      "lynx_url": "https://l.instagram.com/?u=https%3A%2F%2Fwww.nasa.gov%2Fmissions%2Fmoon-base%2Fnasa-provides-progress-update-on-moon-base-rovers%2F&e=AUA_I3XL9MvkXpZs5tFwnd-4x3VJIsmWwGUYtnApTYzm3VkGVJodrR5upjb_Me9Oj3YCowbEoN8KIfrs6rd223ciwlpOsGk5tUxxECQYazGW6tvaxJApN4-_R5bzJ0KYbYy8UmX10ZaYpPufLkMq-g",
      "media_accent_color_hex": "",
      "media_type": "none",
      "title": "Moon Base Updates",
      "url": "https://www.nasa.gov/missions/moon-base/nasa-provides-progress-update-on-moon-base-rovers/",
      "creation_source": "NONE"
    }
  ],
  "profile_pic_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBLhuwEsG5c225AAAAAAAADj9-wPbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=Cr0hv4fRlqAQ7kNvwG0boB3&_nc_oc=AdqGbuXto3OqEHaTOdREmvxvmKeviqF7k19myv90eIvwIH92p8-cChnflz24JHrKkXI&_nc_zt=24&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQUcoDNnXlSutE1feIOEJI_m6KFaYT4J7NtD1O0NAjU2TA&oe=6B271A69",
  "profile_pic_url_hd": "https://scontent-iad3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBLhuwEsG5c225AAAAAAAADj9-wPbkULAAAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=Cr0hv4fRlqAQ7kNvwG0boB3&_nc_oc=AdqGbuXto3OqEHaTOdREmvxvmKeviqF7k19myv90eIvwIH92p8-cChnflz24JHrKkXI&_nc_zt=24&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQUcoDNnXlSutE1feIOEJI_m6KFaYT4J7NtD1O0NAjU2TA&oe=6B271A69",
  "is_private": false,
  "is_verified": true,
  "video_timeline": {
    "count": null,
    "videos": []
  },
  "related_profiles": [],
  "owner_to_timeline_media": {
    "count": null,
    "media": [
      {
        "id": "4052081580616679119",
        "shortcode": "Dg74rqNj37P",
        "type": "Image",
        "product_type": "feed",
        "url": "https://www.instagram.com/p/Dg74rqNj37P/",
        "caption": "Expand your mind...\n\n...say, 3.2 light-years across? This nebula is nicknamed the Exposed Cranium because it looks like a brain inside a skull.\n\n#NASA #Nebula #Brain #Space",
        "hashtags": [
          "#NASA",
          "#Nebula",
          "#Brain",
          "#Space"
        ],
        "dimensions": {
          "width": null,
          "height": null
        },
        "display_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-15/958370209_18679269298049152_7018205160297298275_n.jpg?stp=dst-jpg_e35_s640x640_tt6&_nc_cat=1&ccb=7-5&_nc_sid=18de74&efg=eyJlZmdfdGFnIjoiRkVFRC5iZXN0X2ltYWdlX3VybGdlbi5DMyJ9&_nc_ohc=AWsfij1OObwQ7kNvwEaa8EM&_nc_oc=AdrekhRTahUEVk7VCHNhmQbPcv4OossFo319M4x-dQboqvnqo3QWyiRZCCwaySSWvEc&_nc_zt=23&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_gid=DShlW0fA43yc_taFRS2hqA&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQoVAgAAAA&oh=00_AQVm7s0kEyjo2EIGzHC--GZyAabjKr2Uh5U0Se651n0sGg&oe=6B26FAE8",
        "images": [],
        "owner": {
          "id": "528817151",
          "username": "nasa"
        },
        "is_video": false,
        "has_audio": null,
        "video_url": null,
        "comment": null,
        "likes": null,
        "preview_likes": null,
        "video_view_count": null,
        "thumbnail": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-15/958370209_18679269298049152_7018205160297298275_n.jpg?stp=dst-jpg_e35_s640x640_tt6&_nc_cat=1&ccb=7-5&_nc_sid=18de74&efg=eyJlZmdfdGFnIjoiRkVFRC5iZXN0X2ltYWdlX3VybGdlbi5DMyJ9&_nc_ohc=AWsfij1OObwQ7kNvwEaa8EM&_nc_oc=AdrekhRTahUEVk7VCHNhmQbPcv4OossFo319M4x-dQboqvnqo3QWyiRZCCwaySSWvEc&_nc_zt=23&_nc_ht=scontent-iad3-1.cdninstagram.com&_nc_gid=DShlW0fA43yc_taFRS2hqA&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQoVAgAAAA&oh=00_AQVm7s0kEyjo2EIGzHC--GZyAabjKr2Uh5U0Se651n0sGg&oe=6B26FAE8",
        "timestamp": 1797265788,
        "timestamp_source": "derived_from_id",
        "taken_at_iso": "2026-12-14T16:29:48.000Z"
      },
      {
        "id": "4050012015235429437",
        "shortcode": "Dg0iHhQK_Q9",
        "type": "Video",
        "product_type": "clips",
        "url": "https://www.instagram.com/p/Dg0iHhQK_Q9/",
        "caption": "In 2026, we sent four astronauts around the Moon, announced 25 missions to the Moon Base, flew our experimental X-59 plane over 40 times, and much, much more. #2026Recap #YearInReview #SpaceFacts",
        "hashtags": [
          "#2026Recap",
          "#YearInReview",
          "#SpaceFacts"
        ],
        "dimensions": {
          "width": null,
          "height": null
        },
        "display_url": "https://scontent-iad3-2.cdninstagram.com/v/t51.82787-15/951932484_18677801350049152_8710378086807678228_n.jpg?stp=dst-jpg_e35_s640x640_tt6&_nc_cat=101&_nc_map=urlgen_bucketless&ccb=7-5&_nc_sid=18de74&efg=eyJlZmdfdGFnIjoiQ0xJUFMuYmVzdF9pbWFnZV91cmxnZW4uQzMifQ%3D%3D&_nc_ohc=7VN5pyxAsUgQ7kNvwGzGwbG&_nc_oc=Adpa3hcsc461O3nTrCGpZMU41yO9v9s9JItsXqdI9WiZy306XbNVJQhkiUdYrhIRdi4&_nc_zt=23&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_gid=DShlW0fA43yc_taFRS2hqA&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQoVBAAAAA&oh=00_AQUSjxL13MnszH8kmnGtBaxH5MZ-9gs-_9-DBD51myK-FQ&oe=6B271096",
        "images": [],
        "owner": {
          "id": "528817151",
          "username": "nasa"
        },
        "is_video": true,
        "has_audio": null,
        "video_url": null,
        "comment": null,
        "likes": null,
        "preview_likes": null,
        "video_view_count": null,
        "thumbnail": "https://scontent-iad3-2.cdninstagram.com/v/t51.82787-15/951932484_18677801350049152_8710378086807678228_n.jpg?stp=dst-jpg_e35_s640x640_tt6&_nc_cat=101&_nc_map=urlgen_bucketless&ccb=7-5&_nc_sid=18de74&efg=eyJlZmdfdGFnIjoiQ0xJUFMuYmVzdF9pbWFnZV91cmxnZW4uQzMifQ%3D%3D&_nc_ohc=7VN5pyxAsUgQ7kNvwGzGwbG&_nc_oc=Adpa3hcsc461O3nTrCGpZMU41yO9v9s9JItsXqdI9WiZy306XbNVJQhkiUdYrhIRdi4&_nc_zt=23&_nc_ht=scontent-iad3-2.cdninstagram.com&_nc_gid=DShlW0fA43yc_taFRS2hqA&_nc_ss=79789&_nc_ct=FQQ1Ciw8FQoVBAAAAA&oh=00_AQUSjxL13MnszH8kmnGtBaxH5MZ-9gs-_9-DBD51myK-FQ&oe=6B271096",
        "timestamp": 1797019076,
        "timestamp_source": "derived_from_id",
        "taken_at_iso": "2026-12-11T19:57:56.000Z"
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Instagram Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/instagram/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://www.instagram.com/nasa/"}'
```

## Related APIs

- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
