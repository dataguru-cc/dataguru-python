# Investing.com Market Search API: Python example

Search Investing.com by company name or ticker and get matching stocks, ETFs, indices, funds, bonds, currencies, commodities and crypto with their symbol, exchange, country and page URL.

A working Python example for the DataGuru **Investing.com Market Search API**, a Investing.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/investing-market-search/
- Documentation: https://dataguru.cc/documentation/investing-market-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/investing/markets/search`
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
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `query` | string | yes | Company name, keyword or ticker, e.g. "apple" or "TSLA". |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "apple",
  "total_results": 93,
  "returned_results": 20,
  "results": [
    {
      "id": "6408",
      "name": "Apple Inc",
      "symbol": "AAPL",
      "asset_type": "equities",
      "type_label": "Stock - NASDAQ",
      "exchange": "NASDAQ",
      "country": "USA",
      "url": "https://www.investing.com/equities/apple-computer-inc"
    },
    {
      "id": "959642",
      "name": "Apple Hospitality REIT Inc",
      "symbol": "APLE",
      "asset_type": "equities",
      "type_label": "Stock - NYSE",
      "exchange": "NYSE",
      "country": "USA",
      "url": "https://www.investing.com/equities/apple-hospitality-reit-inc"
    },
    {
      "id": "1210734",
      "name": "T-Rex 2X Long Apple Daily Target ETF",
      "symbol": "AAPX",
      "asset_type": "etf",
      "type_label": "ETF - NYSE",
      "exchange": "NYSE",
      "country": "USA",
      "url": "https://www.investing.com/etfs/aapx"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Investing.com Market Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/investing/markets/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "apple"}'
```

## Related APIs

- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
- [CoinGecko Coin Listings](../../finance/coingecko-coin-listings/) (https://dataguru.cc/apis/coingecko-coin-listings/)
