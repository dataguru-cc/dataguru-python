# Discord Server Details API: Python example

Scrape Discord server metadata, member counts, online users, description, and invite info.

A working Python example for the DataGuru **Discord Server Details API**, a Discord scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/discord-server/
- Documentation: https://dataguru.cc/documentation/discord-server/
- Endpoint: `POST https://api.dataguru.cc/api/v1/discord/server`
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
| `target` | string | yes | Discord server invite code, invite URL, or server vanity URL (e.g. midjourney) |

## Response

Top-level fields: `server_id`, `name`, `profile_url`, `invite_url`, `about`, `about_highlights`, `social_links`, `code_or_slug`, `icon_url`, `banner_url`, `splash_url`, `approximate_member_count`, `approximate_presence_count`, `scraped_at`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "server_id": "662267976984297473",
  "name": "Midjourney",
  "profile_url": "https://discord.com/servers/midjourney-662267976984297473",
  "invite_url": "https://discord.gg/midjourney",
  "about": "Midjourney is a new emerging text-to-image AI that brings your imagination into reality. Simply submit a text prompt and the bot will generate a beautiful piece of art in under 60 seconds. \n\nThis community is ready and eager to help you with anything Midjourney related. Explore our resource channels, prompt-crafting forum and support channels, where our team of guides is ready to help you around…",
  "about_highlights": [
    "🤖 Try out the official Midjourney text-to-image AI",
    "👥 Weekly office hours with newest updates and the future",
    "🎨 Chat with other creators about their real-life projects",
    "🔍 Ask questions and explore prompting tips"
  ],
  "social_links": [],
  "code_or_slug": "midjourney",
  "icon_url": "https://cdn.discordapp.com/icons/662267976984297473/39128f6c9fc33f4c95a27d4c601ad7db.png",
  "banner_url": "https://cdn.discordapp.com/banners/662267976984297473/63249e6867f276efc07d32793b7b3b5a.png",
  "splash_url": "https://cdn.discordapp.com/discovery-splashes/662267976984297473/4798759e115d2500fef16347d578729a.jpg?size=512&format=auto",
  "approximate_member_count": 18070421,
  "approximate_presence_count": 509359,
  "scraped_at": "2026-12-15T13:05:32.846384+00:00",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Discord Server Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/discord/server" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "midjourney"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
