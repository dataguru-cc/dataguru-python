# Yahoo Finance Valuation & Fundamentals API: Python example

Scrape valuation and fundamental metrics from Yahoo Finance including market cap, trailing/forward P/E, EPS, dividend yield, ex-dividend date, target estimate, and beta.

A working Python example for the DataGuru **Yahoo Finance Valuation & Fundamentals API**, a Yahoo Finance scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/yahoo-finance-valuation/
- Documentation: https://dataguru.cc/documentation/yahoo-finance-valuation/
- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/valuation`
- Price: $0.0009 per successful request ($0.90 per 1,000). New accounts get $1.00 of free credit.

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
    "market_capitalization": 4834000000000,
    "pe_ratio_ttm": 37.05,
    "pe_ratio_forward": 35.02,
    "eps_ttm": 8.98,
    "dividend_yield_pct": 0.32,
    "ex_dividend_date": "2026-11-12",
    "one_year_target_estimate": 350.33,
    "beta": 1.07
  },
  "valuation_measures": {
    "market_cap": {
      "Current": 4830000000000,
      "9/30/2026": 4860000000000,
      "6/30/2026": 4250000000000,
      "3/31/2026": 3730000000000,
      "12/31/2025": 4020000000000,
      "9/30/2025": 3780000000000
    },
    "enterprise_value": {
      "Current": 4860000000000,
      "9/30/2026": 4880000000000,
      "6/30/2026": 4270000000000,
      "3/31/2026": 3750000000000,
      "12/31/2025": 4060000000000,
      "9/30/2025": 3830000000000
    },
    "trailing_p_e": {
      "Current": 37.71,
      "9/30/2026": 38.19,
      "6/30/2026": 35.03,
      "3/31/2026": 32.13,
      "12/31/2025": 36.44,
      "9/30/2025": 38.64
    },
    "forward_p_e": {
      "Current": 35.02,
      "9/30/2026": 29.61,
      "6/30/2026": 30.39,
      "3/31/2026": 29.48,
      "12/31/2025": 32.79,
      "9/30/2025": 28.91
    },
    "peg_ratio_current": {
      "Current": 3.82,
      "9/30/2026": 3.4,
      "6/30/2026": 2.68,
      "3/31/2026": 1.97,
      "12/31/2025": 2.04,
      "9/30/2025": 2.6
    },
    "price_sales": {
      "Current": 10.41,
      "9/30/2026": 10.54,
      "6/30/2026": 9.51,
      "3/31/2026": 8.69,
      "12/31/2025": 9.8,
      "9/30/2025": 9.41
    },
    "price_book": {
      "Current": 43.9,
      "9/30/2026": 45.25,
      "6/30/2026": 39.86,
      "3/31/2026": 42.31,
      "12/31/2025": 54.47,
      "9/30/2025": 57.47
    },
    "enterprise_value_revenue": {
      "Current": 10.15,
      "9/30/2026": 10.46,
      "6/30/2026": 9.45,
      "3/31/2026": 8.61,
      "12/31/2025": 9.76,
      "9/30/2025": 9.36
    },
    "enterprise_value_ebitda": {
      "Current": 28.14,
      "9/30/2026": 28.89,
      "6/30/2026": 26.62,
      "3/31/2026": 24.51,
      "12/31/2025": 28.12,
      "9/30/2025": 27.13
    }
  },
  "financial_highlights": {
    "fiscal_year": {
      "fiscal_year_ends": "2026-09-26",
      "most_recent_quarter_mrq": "2026-09-26"
    },
    "profitability": {
      "profit_margin": 27.6,
      "operating_margin_ttm": 33.01
    },
    "management_effectiveness": {
      "return_on_assets_ttm": 25.87,
      "return_on_equity_ttm": 142.26
    },
    "income_statement": {
      "revenue_ttm": 478830000000,
      "revenue_per_share_ttm": 32.66,
      "quarterly_revenue_growth_yoy": 11.7,
      "gross_profit_ttm": 233600000000,
      "ebitda": 171490000000,
      "net_income_avi_to_common_ttm": 132180000000,
      "diluted_eps_ttm": 8.98,
      "quarterly_earnings_growth_yoy": 11.8
    },
    "balance_sheet": {
      "total_cash_mrq": 56720000000,
      "total_cash_per_share_mrq": 3.9,
      "total_debt_mrq": 94480000000,
      "total_debt_equity_mrq": 84.29,
      "current_ratio_mrq": 1.02,
      "book_value_per_share_mrq": 7.71
    },
    "cash_flow_statement": {
      "operating_cash_flow_ttm": 145100000000,
      "levered_free_cash_flow_ttm": 105660000000
    }
  },
  "trading_information": {
    "stock_price_history": {
      "beta_5y_monthly": 1.07,
      "52_week_change": 21.14,
      "s_p_500_52_week_change": 2.71,
      "52_week_high": 360.83,
      "52_week_low": 243.42,
      "50_day_moving_average": 345.95,
      "200_day_moving_average": 309.3
    },
    "share_statistics": {
      "avg_vol_3_month": 42720000,
      "avg_vol_10_day": 36540000,
      "shares_outstanding": 14530000000,
      "implied_shares_outstanding": 14530000000,
      "float": 14510000000,
      "held_by_insiders": 1.69,
      "held_by_institutions": 66.55,
      "shares_short_11_30_2026": 164840000,
      "short_ratio_11_30_2026": 3.23,
      "short_of_float_11_30_2026": 1.14,
      "short_of_shares_outstanding_11_30_2026": 1.13,
      "shares_short_prior_month_10_30_2026": 144790000
    },
    "dividends_splits": {
      "forward_annual_dividend_rate": 1.08,
      "forward_annual_dividend_yield": 0.32,
      "trailing_annual_dividend_rate": 1.06,
      "trailing_annual_dividend_yield": 0.31,
      "5_year_average_dividend_yield": 0.46,
      "payout_ratio": 11.8,
      "dividend_date": "2026-11-16",
      "ex_dividend_date": "2026-11-12",
      "last_split_factor": "4:1",
      "last_split_date": "2020-08-31"
    }
  },
  "analyst_price_targets": {
    "low": 250.0,
    "average": 350.33,
    "current": 332.67,
    "high": 425.0
  },
  "performance_overview": {
    "ytd_return": {
      "AAPL": 22.79,
      "S&P 500 (^GSPC)": 2.03
    },
    "1_year_return": {
      "AAPL": 19.96,
      "S&P 500 (^GSPC)": 2.3
    },
    "3_year_return": {
      "AAPL": 70.1,
      "S&P 500 (^GSPC)": 47.99
    },
    "5_year_return": {
      "AAPL": 95.51,
      "S&P 500 (^GSPC)": 50.72
    }
  },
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
