# Yahoo Finance Valuation & Fundamentals API: Python example

Scrape valuation and fundamental metrics from Yahoo Finance including market cap, trailing/forward P/E, EPS, dividend yield, ex-dividend date, target estimate, and beta.

A working Python example for the DataGuru **Yahoo Finance Valuation & Fundamentals API**, a Yahoo Finance scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/yahoo-finance-valuation/
- Documentation: https://dataguru.cc/documentation/yahoo-finance-valuation/
- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/valuation`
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
| `target` | string | yes | Ticker symbol or Yahoo Finance quote URL, e.g. AAPL |

## Response

Top-level fields: `valuation_and_fundamentals`, `valuation_measures`, `financial_highlights`, `trading_information`, `analyst_price_targets`, `performance_overview`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "valuation_and_fundamentals": {
    "market_capitalization": 0,
    "pe_ratio_ttm": 0.0,
    "pe_ratio_forward": 0.0,
    "eps_ttm": 0.0,
    "dividend_yield_pct": 0.0,
    "ex_dividend_date": "2026-01-01T12:00:00Z",
    "one_year_target_estimate": 0.0,
    "beta": 0.0
  },
  "valuation_measures": {
    "market_cap": {},
    "enterprise_value": {},
    "trailing_p_e": {},
    "forward_p_e": {},
    "peg_ratio_current": {},
    "price_sales": {},
    "price_book": {},
    "enterprise_value_revenue": {},
    "enterprise_value_ebitda": {}
  },
  "financial_highlights": {
    "fiscal_year": {},
    "profitability": {},
    "management_effectiveness": {},
    "income_statement": {},
    "balance_sheet": {},
    "cash_flow_statement": {}
  },
  "trading_information": {
    "stock_price_history": {},
    "share_statistics": {},
    "dividends_splits": {}
  },
  "analyst_price_targets": {
    "low": 0.0,
    "average": 0.0,
    "current": 0.0,
    "high": 0.0
  },
  "performance_overview": {},
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yahoo Finance Valuation & Fundamentals",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yahoo-finance/valuation" \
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
