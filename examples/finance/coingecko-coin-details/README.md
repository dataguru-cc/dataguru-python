# CoinGecko Coin Details API: Python example

Get a cryptocurrency's details from its CoinGecko page, including price, rank, market cap, volume, price changes from 1h to 1y, 24h and all-time highs and lows, supply, contract addresses, links, categories and description.

A working Python example for the DataGuru **CoinGecko Coin Details API**, a CoinGecko scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/coingecko-coin-details/
- Documentation: https://dataguru.cc/documentation/coingecko-coin-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/coingecko/coins/details`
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
| `coin_url` | string | yes | Full CoinGecko coin URL (e.g. https://www.coingecko.com/en/coins/bitcoin). |
| `currency` | string | no | Currency code to quote prices in, e.g. USD, EUR, GBP, BTC (default USD). |

## Response

Top-level fields: `id`, `name`, `symbol`, `slug`, `url`, `image`, `currency`, `rank`, `price`, `percent_change_1h`, `percent_change_24h`, `percent_change_7d`, `percent_change_14d`, `percent_change_30d`, `percent_change_60d`, `percent_change_200d`, `percent_change_1y`, `price_change_24h`, `market_cap`, `market_cap_change_24h`, `fully_diluted_valuation`, `total_value_locked`, `volume_24h`, `high_24h`, `low_24h`, `all_time_high`, `all_time_high_change`, `all_time_high_date`, `all_time_low`, `all_time_low_change`, `all_time_low_date`, `roi_percent`, `circulating_supply`, `total_supply`, `max_supply`, `hashing_algorithm`, `block_time_minutes`, `genesis_date`, `country_origin`, `asset_platform`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": "chainlink",
  "name": "Chainlink",
  "symbol": "LINK",
  "slug": "chainlink",
  "url": "https://www.coingecko.com/en/coins/chainlink",
  "image": "https://coin-images.coingecko.com/coins/images/877/large/Chainlink_Logo_500.png?1760023405",
  "currency": "USD",
  "rank": 17,
  "price": 6.96,
  "percent_change_1h": 0.36225,
  "percent_change_24h": -3.04529,
  "percent_change_7d": -7.23621,
  "percent_change_14d": -24.98527,
  "percent_change_30d": -25.35387,
  "percent_change_60d": -44.63172,
  "percent_change_200d": -21.61224,
  "percent_change_1y": -49.14477,
  "price_change_24h": -0.21862926314833242,
  "market_cap": 5337765226.0,
  "market_cap_change_24h": -3.04529,
  "fully_diluted_valuation": 6960638237.0,
  "total_value_locked": 1578147547.0,
  "volume_24h": 210224336.0,
  "high_24h": 7.28,
  "low_24h": 6.74,
  "all_time_high": 52.7,
  "all_time_high_change": -86.79105,
  "all_time_high_date": "2021-05-09T16:13:57.000Z",
  "all_time_low": 0.148183,
  "all_time_low_change": 4597.33829,
  "all_time_low_date": "2017-11-28T16:00:00.000Z",
  "roi_percent": null,
  "circulating_supply": 766849970.424884,
  "total_supply": 1000000000.0,
  "max_supply": 1000000000.0,
  "hashing_algorithm": null,
  "block_time_minutes": null,
  "genesis_date": "2017-09-16",
  "country_origin": null,
  "asset_platform": "ethereum",
  "sentiment_votes_up_percent": 54.55,
  "watchlist_users": 658904,
  "last_updated": "2026-12-15T13:20:44.000Z",
  "categories": [
    "Infrastructure",
    "Decentralized Finance (DeFi)",
    "Oracle",
    "BNB Chain Ecosystem",
    "Solana Ecosystem"
  ],
  "platforms": [
    {
      "platform": "ethereum",
      "contract_address": "0x514910771af9ca656af840dff83e8264ecf986ca",
      "decimals": 18
    },
    {
      "platform": "monad",
      "contract_address": "0x76f257b1dda5cc71bee4ef637fbdde4c801310a9",
      "decimals": 18
    },
    {
      "platform": "bittensor",
      "contract_address": "0xf09afe78d3c7d359b334d7cb88995751f7ec5e13",
      "decimals": 18
    }
  ],
  "links": {
    "website": [
      "https://chain.link/"
    ],
    "whitepaper": [
      "https://research.chain.link/whitepaper-v2.pdf"
    ],
    "explorers": [
      "https://etherscan.io/token/0x514910771af9ca656af840dff83e8264ecf986ca",
      "https://intel.arkm.com/explorer/token/chainlink",
      "https://ethplorer.io/address/0x514910771af9ca656af840dff83e8264ecf986ca",
      "https://monadscan.com/token/0x76f257b1dda5cc71bee4ef637fbdde4c801310a9",
      "https://taostats.io/subnets/0xf09afe78d3c7d359b334d7cb88995751f7ec5e13/chart"
    ],
    "forums": [
      "https://www.linkedin.com/company/chainlink-labs"
    ],
    "chat": [
      "https://www.instagram.com/chainlinklabs"
    ],
    "announcements": [
      "https://blog.chain.link/"
    ],
    "twitter": [
      "https://x.com/chainlink"
    ],
    "telegram": [
      "https://t.me/chainlinkofficial"
    ],
    "reddit": [
      "https://www.reddit.com/r/Chainlink/"
    ],
    "source_code": [
      "https://github.com/smartcontractkit/chainlink",
      "https://github.com/smartcontractkit/chainlink-ruby"
    ]
  },
  "description": "Chainlink is the industry-standard decentralized oracle network that solves the \"oracle problem\" by connecting smart contracts with real-world data. Blockchains cannot access external information on their own, so Chainlink acts as a secure bridge, enabling smart contracts to react to real-world events using verified, tamper-proof data. It is widely considered one of the first decentralized oracle…",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinGecko Coin Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coingecko/coins/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"coin_url": "https://www.coingecko.com/en/coins/bitcoin"}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
