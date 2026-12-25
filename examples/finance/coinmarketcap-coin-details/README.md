# CoinMarketCap Coin Details API: Python example

Get a cryptocurrency's details from its CoinMarketCap page, including USD price, rank, market cap, volume, price changes, 24h/52-week/all-time highs and lows, supply, contract addresses, links, tags and description.

A working Python example for the DataGuru **CoinMarketCap Coin Details API**, a CoinMarketCap scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/coinmarketcap-coin-details/
- Documentation: https://dataguru.cc/documentation/coinmarketcap-coin-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/coinmarketcap/coins/details`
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
| `coin_url` | string | yes | Full CoinMarketCap coin URL (e.g. https://coinmarketcap.com/currencies/bitcoin/). |

## Response

Top-level fields: `id`, `name`, `symbol`, `slug`, `url`, `logo`, `category`, `status`, `currency`, `rank`, `price`, `percent_change_1h`, `percent_change_24h`, `percent_change_7d`, `percent_change_30d`, `percent_change_1y`, `percent_change_ytd`, `market_cap`, `market_cap_change_24h`, `fully_diluted_market_cap`, `market_cap_dominance`, `volume_24h`, `volume_change_24h`, `volume_rank`, `low_24h`, `high_24h`, `low_52w`, `high_52w`, `all_time_high`, `all_time_high_date`, `all_time_low`, `all_time_low_date`, `circulating_supply`, `total_supply`, `max_supply`, `holder_count`, `watchlist_count`, `date_added`, `date_launched`, `last_updated`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": 1975,
  "name": "Chainlink",
  "symbol": "LINK",
  "slug": "chainlink",
  "url": "https://coinmarketcap.com/currencies/chainlink/",
  "logo": "https://s2.coinmarketcap.com/static/img/coins/64x64/1975.png",
  "category": "token",
  "status": "active",
  "currency": "USD",
  "rank": 14,
  "price": 6.956750949411708,
  "percent_change_1h": 0.416132899291,
  "percent_change_24h": -2.991877005402,
  "percent_change_7d": -6.911768554352,
  "percent_change_30d": -25.441161538565,
  "percent_change_1y": -48.870708058055,
  "percent_change_ytd": -44.727,
  "market_cap": 5334784259.809651,
  "market_cap_change_24h": -2.991877005402,
  "fully_diluted_market_cap": 6956750949.41,
  "market_cap_dominance": 0.3183,
  "volume_24h": 242863442.77576748,
  "volume_change_24h": 68.49676506901,
  "volume_rank": 30,
  "low_24h": 6.743008551457383,
  "high_24h": 7.267701143240762,
  "low_52w": 6.743008551457383,
  "high_52w": 15.743939944272617,
  "all_time_high": 52.87608912,
  "all_time_high_date": "2021-05-10T00:09:09.000Z",
  "all_time_low": 0.1262969970703125,
  "all_time_low_date": "2017-09-23T16:04:28.000Z",
  "circulating_supply": 766849970.424884,
  "total_supply": 1000000000.0,
  "max_supply": 1000000000.0,
  "holder_count": 930940,
  "watchlist_count": 1451276,
  "date_added": "2017-09-20T00:00:00.000Z",
  "date_launched": "2017-09-08T00:00:00.000Z",
  "last_updated": "2026-12-15T13:21:12.133Z",
  "tags": [
    "Platform",
    "Cosmos Ecosystem",
    "DeFi",
    "Privacy",
    "Interoperability"
  ],
  "links": {
    "website": [
      "https://chain.link/"
    ],
    "technical_doc": [
      "https://chain.link/whitepaper"
    ],
    "explorer": [
      "https://etherscan.io/token/0x514910771af9ca656af840dff83e8264ecf986ca",
      "https://bscscan.com/token/0xf8a0bf9cf54bb92f17374d9e9a321e6a111a51bd",
      "https://solscan.io/token/LinkhB3afbBKb2EQQu7s7umdZceV3wcvAUJhQAfQ23L"
    ],
    "source_code": [
      "https://github.com/smartcontractkit/chainlink"
    ],
    "message_board": [
      "https://blog.chain.link/"
    ],
    "chat": [
      "https://t.me/chainlinkofficial"
    ],
    "announcement": [
      "https://blog.chain.link/"
    ],
    "reddit": [
      "https://reddit.com/r/chainlink"
    ],
    "facebook": [
      "https://www.facebook.com/chainlink.smartcontract"
    ],
    "twitter": [
      "https://twitter.com/Chainlink"
    ]
  },
  "platforms": [
    {
      "platform": "Ethereum",
      "contract_address": "0x514910771af9ca656af840dff83e8264ecf986ca",
      "explorer_url": "https://etherscan.io/token/0x514910771af9ca656af840dff83e8264ecf986ca"
    },
    {
      "platform": "BNB Smart Chain (BEP20)",
      "contract_address": "0xf8a0bf9cf54bb92f17374d9e9a321e6a111a51bd",
      "explorer_url": "https://bscscan.com/token/0xf8a0bf9cf54bb92f17374d9e9a321e6a111a51bd"
    },
    {
      "platform": "Solana",
      "contract_address": "LinkhB3afbBKb2EQQu7s7umdZceV3wcvAUJhQAfQ23L",
      "explorer_url": "https://solscan.io/token/LinkhB3afbBKb2EQQu7s7umdZceV3wcvAUJhQAfQ23L"
    }
  ],
  "related_coins": [
    {
      "name": "Uniswap",
      "slug": "uniswap",
      "url": "https://coinmarketcap.com/currencies/uniswap/",
      "price": 3.908902171194401,
      "percent_change_24h": -2.181317251459
    },
    {
      "name": "Oasis",
      "slug": "oasis-network",
      "url": "https://coinmarketcap.com/currencies/oasis-network/",
      "price": 0.0033694727009295987,
      "percent_change_24h": -5.057741247693
    },
    {
      "name": "Band",
      "slug": "band-protocol",
      "url": "https://coinmarketcap.com/currencies/band-protocol/",
      "price": 0.11565658018642412,
      "percent_change_24h": -3.86220968237
    }
  ],
  "description": "What Is Chainlink (LINK)?\n\nFounded in 2017, Chainlink is the standard for onchain finance, enabling high-quality data, secure cross-chain interoperability, and compliant connectivity across global markets. Chainlink powers leading tokenized assets, financial institutions, market infrastructures, and decentralized applications by providing secure access to real-world data, cross-chain messaging…",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinMarketCap Coin Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coinmarketcap/coins/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"coin_url": "https://coinmarketcap.com/currencies/bitcoin/"}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinGecko Coin Listings](../../finance/coingecko-coin-listings/) (https://dataguru.cc/apis/coingecko-coin-listings/)
