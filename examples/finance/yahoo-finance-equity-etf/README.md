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
    "ticker_symbol": "AAPL",
    "company_name": "Apple Inc.",
    "exchange": "NASDAQ",
    "real_time_price": 333.11,
    "change_points": 0.44,
    "change_percentage": 0.13,
    "previous_close": 332.67,
    "open": 332.21,
    "bid_ask": {
      "bid": 330.02,
      "ask": 334.97,
      "bid_size": 400,
      "ask_size": 400
    },
    "days_range": {
      "low": 330.38,
      "high": 333.37
    },
    "fifty_two_week_range": {
      "low": 243.42,
      "high": 360.83
    },
    "volume": 2483175,
    "average_volume": 42717063,
    "currency": "USD"
  },
  "extended_hours": {},
  "additional_quote_statistics": {
    "market_cap_intraday": 4841000000000,
    "beta_5y_monthly": 1.07,
    "pe_ratio_ttm": 37.09,
    "eps_ttm": 8.98,
    "earnings_date_est": "Jan 28, 2027",
    "forward_dividend_yield": "1.08 (0.32%)",
    "1y_target_est": 350.33,
    "morningstar_rating": "Rating available with Stock Picks access"
  },
  "company_overview": {
    "description": "Apple Inc. designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and accessories. The company offers iPhone, a line of smartphones; Mac, a line of personal computers; iPad, a line of multi-purpose tablets; and wearables, home, and accessories, including Apple Watch, AirPods, Beats products, Apple Vision Pro, Apple TV 4K, HomePod, and Apple HomeView, as well as…",
    "website": "https://www.apple.com",
    "full_time_employees": 167000,
    "fiscal_year_ends": "September 26",
    "sector": "Technology",
    "industry": "Consumer Electronics"
  },
  "performance_overview": {
    "ytd_return": {
      "AAPL": 22.95,
      "S&P 500 (^GSPC)": 2.38
    },
    "1_year_return": {
      "AAPL": 21.94,
      "S&P 500 (^GSPC)": 2.82
    },
    "3_year_return": {
      "AAPL": 70.78,
      "S&P 500 (^GSPC)": 48.51
    },
    "5_year_return": {
      "AAPL": 90.34,
      "S&P 500 (^GSPC)": 48.8
    }
  },
  "analyst_price_targets": {
    "low": 250.0,
    "average": 350.33,
    "current": 333.11,
    "high": 425.0
  },
  "people_also_watch": [
    {
      "ticker_symbol": "AMZN",
      "company_name": "Amazon.com, Inc.",
      "price": 256.67,
      "change_percentage": 1.34
    },
    {
      "ticker_symbol": "TSLA",
      "company_name": "Tesla, Inc.",
      "price": 376.58,
      "change_percentage": 3.86
    },
    {
      "ticker_symbol": "GOOG",
      "company_name": "Alphabet Inc.",
      "price": 264.85,
      "change_percentage": 0.69
    }
  ],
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
