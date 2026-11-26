# CoinGecko Coin Listings API: Python example

Get CoinGecko's ranked cryptocurrency list, optionally for one category, with each coin's price, market cap, 24h volume, supply, all-time high and low and 1h/24h/7d/30d/1y price changes in your chosen currency.

A working Python example for the DataGuru **CoinGecko Coin Listings API**, a CoinGecko scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/coingecko-coin-listings/
- Documentation: https://dataguru.cc/documentation/coingecko-coin-listings/
- Endpoint: `POST https://api.dataguru.cc/api/v1/coingecko/coins/listings`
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
| `category` | string | no | Optional CoinGecko category id to list only that category, e.g. layer-1, decentralized-finance-defi, meme-token. |
| `currency` | string | no | Currency code to quote prices in, e.g. USD, EUR, GBP, BTC (default USD). |
| `limit` | integer | no | Number of coins to return, starting from the top (1-500). Default: `100`. |
| `sort` | string | no | Rank coins by this field, highest first. Default: `market_cap`. |

## Response

Top-level fields: `currency`, `sort`, `category`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "currency": "USD",
  "sort": "string",
  "category": "string",
  "returned_results": 0,
  "results": [
    {
      "rank": 0,
      "id": "1234567890",
      "name": "string",
      "symbol": "string",
      "url": "https://example.com/...",
      "image": "string",
      "currency": "USD",
      "price": 0.0,
      "market_cap": 0.0,
      "fully_diluted_valuation": 0.0,
      "volume_24h": 0.0,
      "high_24h": 0.0,
      "low_24h": 0.0,
      "price_change_24h": 0.0,
      "percent_change_1h": 0.0,
      "percent_change_24h": 0.0,
      "percent_change_7d": 0.0,
      "percent_change_30d": 0.0,
      "percent_change_1y": 0.0,
      "market_cap_change_24h": 0.0,
      "circulating_supply": 0.0,
      "total_supply": 0.0,
      "max_supply": 0.0,
      "all_time_high": 0.0,
      "all_time_high_change": 0.0,
      "all_time_high_date": "2026-01-01T12:00:00Z",
      "all_time_low": 0.0,
      "all_time_low_change": 0.0,
      "all_time_low_date": "2026-01-01T12:00:00Z",
      "roi_percent": 0.0,
      "last_updated": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinGecko Coin Listings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coingecko/coins/listings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
