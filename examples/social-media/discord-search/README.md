# Discord Server Search API: Python example

Search public Discord servers and communities by keyword.

A working Python example for the DataGuru **Discord Server Search API**, a Discord scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/discord-search/
- Documentation: https://dataguru.cc/documentation/discord-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/discord/search`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Max number of servers to return Default: `25`. |
| `query` | string | yes | Search term or community keyword, e.g. gaming |

## Response

Top-level fields: `query`, `category`, `search_url`, `total_results`, `scraped_at`, `servers`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "gaming",
  "category": "gaming",
  "search_url": "https://discord.com/servers/gaming",
  "total_results": 12,
  "scraped_at": "2026-12-15T13:05:34.142106+00:00",
  "servers": [
    {
      "rank": 1,
      "server_id": "1193841000108531764",
      "name": "Marvel Rivals",
      "profile_url": "https://discord.com/servers/marvel-rivals-1193841000108531764",
      "invite_url": "https://discord.gg/marvel-rivals-1193841000108531764",
      "about": "Hey Rivals, join us for all the latest news, updates, and cool events happening in Marvel Rivals! \n\nOur server is a chill space to connect with fellow players, share strategies, and have fun together. Whether you’re a hardcore fan or just a casual one, there’s something for all of you here. Dive in and make friends!",
      "about_highlights": [
        "📣 Be the first to know about game updates and patch notes",
        "🎁 Win huge prizes from regular events",
        "💪 Find friends to play with in our LFG channels",
        "⚡ Give feedback to the Marvel Rivals team"
      ],
      "approximate_online": 660217,
      "approximate_members": 4613637,
      "icon_url": "https://cdn.discordapp.com/icons/1193841000108531764/807325567b1a89e4e6b14d2e33fa36e1.png?size=256&format=auto"
    },
    {
      "rank": 3,
      "server_id": "322850917248663552",
      "name": "Official Fortnite",
      "profile_url": "https://discord.com/servers/official-fortnite-322850917248663552",
      "invite_url": "https://discord.gg/official-fortnite-322850917248663552",
      "about": "Jump on the Battle Bus and join the biggest Fortnite party on Discord, hosted by Epic Games!\n\nDrop a follow for news on the latest game updates, collaborations, season launches, and more - if it's in Fortnite, it's in here!\n\nWe have dedicated channels for Battle Royale and Zero Build LFG, tips & tricks for Save The World commanders, forums highlighting amazing community art, and chat channels to…",
      "about_highlights": [
        "📣 The #1 source of Fortnite info on Discord straight from Epic Games!",
        "🎮 Chat about everything Battle Royale, Zero Build, Reload, Save The World, Creative & UEFN, and more!",
        "🎨 Share your top clips, Fortography screenshots, concept art, and highlights with the Fortnite fam!",
        "👋 Need help? We got community support forums and LFG channels to get you back in the game"
      ],
      "approximate_online": 246246,
      "approximate_members": 2443504,
      "icon_url": "https://cdn.discordapp.com/icons/322850917248663552/505d66e17618e09340fcb5c5a6f4e3eb.png?size=256&format=auto"
    },
    {
      "rank": 4,
      "server_id": "679875946597056683",
      "name": "VALORANT",
      "profile_url": "https://discord.com/servers/valorant-679875946597056683",
      "invite_url": "https://discord.gg/valorant-679875946597056683",
      "about": "This is the official Discord server for the free-to-play first-person hero shooter developed and published by Riot Games: VALORANT.\n\nOur server is English speaking but open to all regions. We host community events and keep our users up to date with the latest VALORANT news and updates.\n\nFeel free to talk about the game, its esports, or about anything else in our server!",
      "about_highlights": [
        "📰 Latest VALORANT news",
        "🎉 Fun community events",
        "🎮 Talk about your favourite esports",
        "👥 Find people to play with"
      ],
      "approximate_online": 336814,
      "approximate_members": 3115569,
      "icon_url": "https://cdn.discordapp.com/icons/679875946597056683/10240ea5382f59bec67c9ee580825586.png?size=256&format=auto"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Discord Server Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/discord/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "gaming"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
