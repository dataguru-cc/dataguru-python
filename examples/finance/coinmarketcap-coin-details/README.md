# CoinMarketCap Coin Details API: Python example

Get a cryptocurrency's details from its CoinMarketCap page, including USD price, rank, market cap, volume, price changes, 24h/52-week/all-time highs and lows, supply, contract addresses, links, tags and description.

A working Python example for the DataGuru **CoinMarketCap Coin Details API**, a CoinMarketCap scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/coinmarketcap-coin-details/
- Documentation: https://dataguru.cc/documentation/coinmarketcap-coin-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/coinmarketcap/coins/details`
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
| `coin_url` | string | yes | Full CoinMarketCap coin URL (e.g. https://coinmarketcap.com/currencies/bitcoin/). |

## Response

Top-level fields: `id`, `name`, `symbol`, `slug`, `url`, `logo`, `category`, `status`, `currency`, `rank`, `price`, `percent_change_1h`, `percent_change_24h`, `percent_change_7d`, `percent_change_30d`, `percent_change_1y`, `percent_change_ytd`, `market_cap`, `market_cap_change_24h`, `fully_diluted_market_cap`, `market_cap_dominance`, `volume_24h`, `volume_change_24h`, `volume_rank`, `low_24h`, `high_24h`, `low_52w`, `high_52w`, `all_time_high`, `all_time_high_date`, `all_time_low`, `all_time_low_date`, `circulating_supply`, `total_supply`, `max_supply`, `holder_count`, `watchlist_count`, `date_added`, `date_launched`, `last_updated`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": 0,
  "name": "string",
  "symbol": "string",
  "slug": "string",
  "url": "https://example.com/...",
  "logo": "string",
  "category": "string",
  "status": "string",
  "currency": "USD",
  "rank": 0,
  "price": 0.0,
  "percent_change_1h": 0.0,
  "percent_change_24h": 0.0,
  "percent_change_7d": 0.0,
  "percent_change_30d": 0.0,
  "percent_change_1y": 0.0,
  "percent_change_ytd": 0.0,
  "market_cap": 0.0,
  "market_cap_change_24h": 0.0,
  "fully_diluted_market_cap": 0.0,
  "market_cap_dominance": 0.0,
  "volume_24h": 0.0,
  "volume_change_24h": 0.0,
  "volume_rank": 0,
  "low_24h": 0.0,
  "high_24h": 0.0,
  "low_52w": 0.0,
  "high_52w": 0.0,
  "all_time_high": 0.0,
  "all_time_high_date": "2026-01-01T12:00:00Z",
  "all_time_low": 0.0,
  "all_time_low_date": "2026-01-01T12:00:00Z",
  "circulating_supply": 0.0,
  "total_supply": 0.0,
  "max_supply": 0.0,
  "holder_count": 0,
  "watchlist_count": 0,
  "date_added": "string",
  "date_launched": "string",
  "last_updated": "string",
  "tags": [
    "string"
  ],
  "links": {},
  "platforms": [
    {
      "platform": "string",
      "contract_address": "string",
      "explorer_url": "https://example.com/..."
    }
  ],
  "related_coins": [
    {
      "name": "string",
      "slug": "string",
      "url": "https://example.com/...",
      "price": 0.0,
      "percent_change_24h": 0.0
    }
  ],
  "description": "string",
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
