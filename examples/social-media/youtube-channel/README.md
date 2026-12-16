# YouTube Channel Details API: Python example

Scrape YouTube channel metadata, subscriber count, total video count, description, and links.

A working Python example for the DataGuru **YouTube Channel Details API**, a YouTube scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/youtube-channel/
- Documentation: https://dataguru.cc/documentation/youtube-channel/
- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/channel`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `target` | string | yes | YouTube channel URL or @handle |

## Response

Top-level fields: `about`, `channel`, `highlighted_video`, `videos_sections`, `shorts_sections`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "about": {
    "description": "SUBSCRIBE FOR A COOKIE! New MrBeast or MrBeast Gaming video every single Saturday at noon eastern time! Accomplishments: - Raised $20,000,000 To Plant 20,000,000 Trees - Removed 30,000,000 pounds of trash from the ocean - Helped 2,000 people walk again - Helped 1,000 blind people see - Helped 1,000 deaf people hear - Built wells in Africa - Built and gave away 100 houses - Adopted every dog in a…",
    "subscribers": "530M subscribers",
    "subscribers_extracted": 530000000,
    "videos": "1,021 videos",
    "views": "150,233,482,318 views",
    "joined_date_text": "Joined Feb 19, 2012",
    "joined_date": "2012-02-19",
    "links": [
      "https://www.instagram.com/mrbeast/",
      "https://twitter.com/MrBeast",
      "https://facebook.com/mrbeast/"
    ]
  },
  "channel": {
    "handle": "http://www.youtube.com/@MrBeast",
    "id": "UCX6OQ3DkcsbYNE6H8uQQuVA",
    "title": "MrBeast",
    "subscribers": "530M subscribers",
    "videos": "1,021 videos",
    "description": "SUBSCRIBE FOR A COOKIE! New MrBeast or MrBeast Gaming video every single Saturday at noon eastern time! Accomplishments: - Raised $20,000,000 To Plant 20,000,000 Trees - Removed 30,000,000 pounds of trash from the ocean - Helped 2,000 people walk again - Helped 1,000 blind people see - Helped 1,000 deaf people hear - Built wells in Africa - Built and gave away 100 houses - Adopted every dog in a…",
    "keywords": "mrbeast6000 beast mrbeast Mr.Beast mr",
    "available_countries": [
      "BM",
      "CA",
      "RE",
      "BT",
      "MA"
    ],
    "tags": [],
    "facebook_profile_id": "mrbeast",
    "first_link": "https://www.instagram.com/mrbeast/",
    "is_family_safe": true,
    "avatar": "https://yt3.googleusercontent.com/nxYrc_1_2f77DoBadyxMTmv7ZpRZapHR5jbuYe7PlPd5cIRJxtNNEYyOC0ZsxaDyJJzXrnJiuDE=s900-c-k-c0x00ffffff-no-rj",
    "banner": "https://yt3.googleusercontent.com/mHMO_eEMp0dPvh0ADwXhPXNYb_GnjSVsLI8biqF1CpxT8OPl7izhNQsDPD3JHhd5y5Mg9GrP=w2560-fcrop64=1,00005a57ffffa5a8-k-c0xffffffff-no-nd-rj"
  },
  "highlighted_video": {
    "id": "6C-xmYnZ_Rc",
    "title": "Drive Around Earth In Lamborghini, Keep It!",
    "link": "https://www.youtube.com/watch?v=6C-xmYnZ_Rc",
    "description": "Want a chance to win this Lambo? Download Whatnot, follow me so you get notified when the 100 car giveaway stream starts. We’re streaming live at 11/29 at 2 PM ET and when we hit 1M viewers we’re giving away the Lambo. So tell your friends and family to join too! ",
    "external_links": [
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1haWY4MkczdUk0ZVJBNVA4Umc3bXhZb3xBTnNnTVlUV0I1a1EtNktrOEY3ZGxsNXd2WDJKWHlfUTZyYWpzSml1MU5GN2otZy1Qd2owNWZ2SU1jLTQxUExuN0pQS3hxMHg1eFRCV081RmwtZXhicWxCcVBRNjFaZDlrN1Mt&q=https%3A%2F%2Fwhatnot.com%2Finvite%2Fmrbeast",
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1haE43cHhrYzNWME5qa0pQX3RfT2VtUHxBTnNnTVlSdkRCZkFPNDItS2Y2YzhwZVB2VmVJYVZOd2g1WjJpY1BZTi1rNktuTUNYMF9memJtYWp5YkpGdzR6NENvdFJtS3pJSFRSSkJOc1RPNUxkaWZQbXp0QXJfMkNfQzNs&q=https%3A%2F%2Fstarbucks.app.link%2FMrBeast",
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1hakZkSm1FUTFRcDVwWmpJNU5ZWUR2U3xBTnNnTVlTTW14WGw1Yy1NQ2hyV2FoSXo5ZTI0bXdUTlBxVGpEZTNDb1NjcTlUZDQ2UzRjUmlLWG1MZU4tVlBzdllvTTF0UlR2ckJPYmxUQ1g0TW9uNnk1eU9aemY3aUtRaVFr&q=https%3A%2F%2Fwww.walmart.com%2Fbrowse%2F0%3Ffacet%3Dbrand%253AMrBeast%2BLab%26sort%3Dnew",
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1hZ0cyUWJ1djJMckRMS1I2WTBnZXJBVnxBTnNnTVlTZzFYQk01N0daNVNOaUVZZE5XelpSSlVXN2FPQWJHY0V4T0d0Snc3LXJid19IVi1yS2ZxLTFDbFNKQlR2SzNtOVdCeVNQN3VlVUd0SEp3TTkwdDhDZTJzOG80QVFl&q=https%3A%2F%2Fwww.target.com%2Fb%2Fmrbeast-lab%2F-%2FN-q643leplfr8",
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1hZ09yaGlYSmdWdWNORy1LTkFoc2g0YXxBTnNnTVlTMjMtMk9jbURQaDdjV2Rsd1JncFZGY1VTNlkwUWdsVHVsdzBJaHY3Y3BaeUhJcnliN0VyMjhjZ1IxUzRlZEZDVFlPQ1N4eTRkY1RSOTUwTV9oeXkyMXRaU2Qyc0to&q=https%3A%2F%2Fwww.amazon.com%2Fstores%2FMrBeastLab%2Fpage%2F014CEE25-218D-402D-9147-023CB9E503D6"
    ],
    "views": "142778468",
    "published_time": "2w ago"
  },
  "videos_sections": [
    {
      "section_title": "New Uploads",
      "videos": []
    },
    {
      "section_title": "Popular videos",
      "videos": []
    },
    {
      "section_title": "Sub To All Channels For Cookie",
      "videos": []
    }
  ],
  "shorts_sections": [],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "YouTube Channel Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/youtube/channel" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "@MrBeast"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
