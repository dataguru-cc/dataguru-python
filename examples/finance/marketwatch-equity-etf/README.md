# MarketWatch Equity & ETF Quote API: Python example

Scrape equity and ETF quote data from MarketWatch including real-time price, change, bid/ask, ranges, volume, and exchange.

A working Python example for the DataGuru **MarketWatch Equity & ETF Quote API**, a MarketWatch scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/marketwatch-equity-etf/
- Documentation: https://dataguru.cc/documentation/marketwatch-equity-etf/
- Endpoint: `POST https://api.dataguru.cc/api/v1/marketwatch/equity-etf`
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
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or MarketWatch quote URL, e.g. AAPL or SPY |

## Response

Top-level fields: `equity_and_etf_data`, `extended_hours`, `additional_quote_statistics`, `company_overview`, `performance_overview`, `analyst_price_targets`, `people_also_watch`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "equity_and_etf_data": {
    "ticker_symbol": "AAPL",
    "company_name": "Apple Inc.",
    "exchange": "NASDAQ",
    "real_time_price": 331.44,
    "change_points": -1.23,
    "change_percentage": -0.37,
    "previous_close": 332.67,
    "open": 339.73,
    "bid_ask": {
      "bid": null,
      "ask": null,
      "bid_size": null,
      "ask_size": null
    },
    "days_range": {
      "low": 331.28,
      "high": 340.46
    },
    "fifty_two_week_range": {
      "low": 243.42,
      "high": 360.83
    },
    "volume": 46800000,
    "average_volume": 42500000,
    "currency": "USD"
  },
  "extended_hours": {
    "session": "pre_market",
    "price": 331.44,
    "change_points": -1.23,
    "change_percentage": -0.37
  },
  "additional_quote_statistics": {
    "market_cap": 4830000000000,
    "shares_outstanding": 14530000000,
    "public_float": 14510000000,
    "beta": 1.13,
    "rev_per_employee": 2867000,
    "p_e_ratio": 37.07,
    "eps": 8.97,
    "yield": 0.32,
    "dividend": 0.27,
    "ex_dividend_date": "2026-11-12",
    "short_interest": 164840000,
    "of_float_shorted": 1.14
  },
  "company_overview": {
    "description": "Apple, Inc. engages in the design, manufacture, and sale of smartphones, personal computers, tablets, wearables and accessories, and other varieties of related services. It operates through the following geographical segments: Americas, Europe, Greater China, Japan, and Rest of Asia Pacific. The Americas segment includes North and South America. The Europe segment consists of European countries…"
  },
  "performance_overview": {
    "5_day": -6.04,
    "1_month": -5.47,
    "3_month": 0.4,
    "ytd": 22.37,
    "1_year": 21.14
  },
  "analyst_price_targets": {},
  "people_also_watch": [
    {
      "ticker_symbol": "MSFT",
      "company_name": "Microsoft Corp.",
      "change_percentage": -2.66,
      "market_cap": 3270000000000
    },
    {
      "ticker_symbol": "GOOG",
      "company_name": "Alphabet Inc. Cl C",
      "change_percentage": -0.66,
      "market_cap": 3260000000000
    },
    {
      "ticker_symbol": "GOOGL",
      "company_name": "Alphabet Inc. Cl A",
      "change_percentage": -0.84,
      "market_cap": 3240000000000
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "MarketWatch Equity & ETF Quote",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/marketwatch/equity-etf" \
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
