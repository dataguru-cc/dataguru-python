# Yahoo Finance Equity & ETF Quote API: Python example

Scrape equity and ETF quote data from Yahoo Finance including real-time price, change, bid/ask, ranges, volume, and exchange.

A working Python example for the DataGuru **Yahoo Finance Equity & ETF Quote API**, a Yahoo Finance scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/yahoo-finance-equity-etf/
- Documentation: https://dataguru.cc/documentation/yahoo-finance-equity-etf/
- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/equity-etf`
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
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or Yahoo Finance quote URL, e.g. AAPL or SPY |

## Response

Top-level fields: `equity_and_etf_data`, `extended_hours`, `additional_quote_statistics`, `company_overview`, `performance_overview`, `analyst_price_targets`, `people_also_watch`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "equity_and_etf_data": {
    "ticker_symbol": "string",
    "company_name": "string",
    "exchange": "string",
    "real_time_price": 0.0,
    "change_points": 0.0,
    "change_percentage": 0.0,
    "previous_close": 0.0,
    "open": 0.0,
    "bid_ask": {
      "bid": 0.0,
      "ask": 0.0,
      "bid_size": 0,
      "ask_size": 0
    },
    "days_range": {
      "low": 0.0,
      "high": 0.0
    },
    "fifty_two_week_range": {
      "low": 0.0,
      "high": 0.0
    },
    "volume": 0,
    "average_volume": 0,
    "currency": "USD"
  },
  "extended_hours": {
    "session": "string",
    "price": 0.0,
    "change_points": 0.0,
    "change_percentage": 0.0
  },
  "additional_quote_statistics": {},
  "company_overview": {
    "description": "string",
    "website": "string",
    "full_time_employees": 0,
    "fiscal_year_ends": "string",
    "sector": "string",
    "industry": "string",
    "fund_family": "string",
    "fund_category": "string",
    "net_assets": 0,
    "inception_date": "2026-01-01T12:00:00Z"
  },
  "performance_overview": {},
  "analyst_price_targets": {
    "low": 0.0,
    "average": 0.0,
    "current": 0.0,
    "high": 0.0
  },
  "people_also_watch": [
    {
      "ticker_symbol": "string",
      "company_name": "string",
      "price": 0.0,
      "change_percentage": 0.0
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yahoo Finance Equity & ETF Quote",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yahoo-finance/equity-etf" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "AAPL"}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
