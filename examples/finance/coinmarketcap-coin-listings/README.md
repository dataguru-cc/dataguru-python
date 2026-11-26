# CoinMarketCap Coin Listings API: Python example

Get CoinMarketCap's ranked cryptocurrency list with each coin's price, market cap, 24h volume, supply and 1h/24h/7d/30d/1y price changes in your chosen currency.

A working Python example for the DataGuru **CoinMarketCap Coin Listings API**, a CoinMarketCap scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/coinmarketcap-coin-listings/
- Documentation: https://dataguru.cc/documentation/coinmarketcap-coin-listings/
- Endpoint: `POST https://api.dataguru.cc/api/v1/coinmarketcap/coins/listings`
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
| `currency` | string | no | Fiat currency code to quote prices in, e.g. USD, EUR, GBP (default USD). |
| `limit` | integer | no | Number of coins to return, starting from the top (1-500). Default: `100`. |
| `sort` | string | no | Rank coins by this field, highest first. Default: `market_cap`. |

## Response

Top-level fields: `currency`, `sort`, `total_coins`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "currency": "USD",
  "sort": "string",
  "total_coins": 0,
  "returned_results": 0,
  "results": [
    {
      "rank": 0,
      "id": 0,
      "name": "string",
      "symbol": "string",
      "slug": "string",
      "url": "https://example.com/...",
      "logo": "string",
      "currency": "USD",
      "price": 0.0,
      "market_cap": 0.0,
      "fully_diluted_market_cap": 0.0,
      "volume_24h": 0.0,
      "market_cap_dominance": 0.0,
      "percent_change_1h": 0.0,
      "percent_change_24h": 0.0,
      "percent_change_7d": 0.0,
      "percent_change_30d": 0.0,
      "percent_change_1y": 0.0,
      "circulating_supply": 0.0,
      "total_supply": 0.0,
      "max_supply": 0.0,
      "market_pair_count": 0,
      "date_added": "string",
      "last_updated": "string",
      "tags": [
        "string"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinMarketCap Coin Listings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coinmarketcap/coins/listings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
- [CoinGecko Coin Listings](../../finance/coingecko-coin-listings/) (https://dataguru.cc/apis/coingecko-coin-listings/)
