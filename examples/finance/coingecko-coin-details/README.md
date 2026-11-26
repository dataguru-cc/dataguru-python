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
  "id": "1234567890",
  "name": "string",
  "symbol": "string",
  "slug": "string",
  "url": "https://example.com/...",
  "image": "string",
  "currency": "USD",
  "rank": 0,
  "price": 0.0,
  "percent_change_1h": 0.0,
  "percent_change_24h": 0.0,
  "percent_change_7d": 0.0,
  "percent_change_14d": 0.0,
  "percent_change_30d": 0.0,
  "percent_change_60d": 0.0,
  "percent_change_200d": 0.0,
  "percent_change_1y": 0.0,
  "price_change_24h": 0.0,
  "market_cap": 0.0,
  "market_cap_change_24h": 0.0,
  "fully_diluted_valuation": 0.0,
  "total_value_locked": 0.0,
  "volume_24h": 0.0,
  "high_24h": 0.0,
  "low_24h": 0.0,
  "all_time_high": 0.0,
  "all_time_high_change": 0.0,
  "all_time_high_date": "2026-01-01T12:00:00Z",
  "all_time_low": 0.0,
  "all_time_low_change": 0.0,
  "all_time_low_date": "2026-01-01T12:00:00Z",
  "roi_percent": 0.0,
  "circulating_supply": 0.0,
  "total_supply": 0.0,
  "max_supply": 0.0,
  "hashing_algorithm": "string",
  "block_time_minutes": 0,
  "genesis_date": "2026-01-01T12:00:00Z",
  "country_origin": "string",
  "asset_platform": "string",
  "sentiment_votes_up_percent": 0.0,
  "watchlist_users": 0,
  "last_updated": "string",
  "categories": [
    "string"
  ],
  "platforms": [
    {
      "platform": "string",
      "contract_address": "string",
      "decimals": 0
    }
  ],
  "links": {},
  "description": "string",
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
