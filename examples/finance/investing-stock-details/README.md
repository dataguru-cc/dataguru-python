# Investing.com Stock Details API: Python example

Get a stock's quote from its Investing.com page, including price, change, volume, market cap, key ratios, company profile, earnings, analyst consensus, technical summary and dividends.

A working Python example for the DataGuru **Investing.com Stock Details API**, a Investing.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/investing-stock-details/
- Documentation: https://dataguru.cc/documentation/investing-stock-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/investing/stocks/details`
- Price: $0.0029 per successful request ($2.90 per 1,000). New accounts get $1.00 of free credit.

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
| `stock_url` | string | yes | Full Investing.com stock URL (e.g. https://www.investing.com/equities/apple-computer-inc). |

## Response

Top-level fields: `url`, `id`, `name`, `short_name`, `symbol`, `isin`, `exchange`, `exchange_full_name`, `country`, `currency`, `is_market_open`, `is_delayed`, `price`, `market_cap`, `price_change_percent`, `key_stats`, `profile`, `earnings`, `analyst_consensus`, `technical_summary`, `dividends`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://www.investing.com/equities/apple-computer-inc",
  "id": "6408",
  "name": "Apple Inc",
  "short_name": "Apple",
  "symbol": "AAPL",
  "isin": null,
  "exchange": "NASDAQ",
  "exchange_full_name": "Nasdaq Stock Exchange",
  "country": "United States",
  "currency": "USD",
  "is_market_open": true,
  "is_delayed": false,
  "price": {
    "last": 332.18,
    "change": -0.49,
    "change_percent": -0.15,
    "previous_close": 332.67,
    "open": 332.42,
    "day_high": 332.92,
    "day_low": 330.38,
    "fifty_two_week_high": 360.83,
    "fifty_two_week_low": 243.42,
    "bid": null,
    "ask": null,
    "volume": 1927737,
    "average_volume": 42513918,
    "last_update": "2026-12-15T14:35:39Z",
    "extended_hours": null
  },
  "market_cap": 4817273011180.0,
  "price_change_percent": {
    "1d": -0.15,
    "1w": -6.2957,
    "1m": -6.8796,
    "3m": 0.1268,
    "6m": 11.9223,
    "ytd": 22.0334,
    "1y": 21.0317,
    "3y": 67.9202,
    "5y": 85.0307
  },
  "key_stats": {
    "Prev. Close": "332.67",
    "Open": "332.42",
    "Day's Range": "330.38 - 332.92",
    "52 wk Range": "243.42 - 360.83",
    "Volume": "1.81M",
    "Average Vol. (3m)": "42.72M",
    "1-Year Change": "21.8%",
    "Book Value / Share": "7.68",
    "Market Cap": "4.82T",
    "Shares Outstanding": "14.53B",
    "Revenue": "478.83B",
    "Net Income": "132.18B",
    "EPS": "9.01",
    "Next Earnings Date": "Feb 04, 2027",
    "Dividend (Yield)": "1.08 (0.3%)",
    "Relative Strength Index (14d)": "37.54",
    "P/E Ratio": "36.9x",
    "Return on Assets": "34.6%",
    "Return on Equity": "142.3%",
    "Gross Profit Margin": "48.8%",
    "Price/Book": "43.1x",
    "EBITDA": "171.49B",
    "EV/EBITDA": "27.9x",
    "Beta": "1.07"
  },
  "profile": {
    "sector": "Technology",
    "industry": "Computers, Phones & Household Electronics",
    "employees": 167000,
    "equity_type": "ORD",
    "description": "Apple Inc. designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and accessories. The company offers iPhone, a line of smartphones; Mac, a line of personal computers; iPad, a line of multi-purpose tablets; and wearables, home, and accessories, including Apple Watch, AirPods, Beats products, Apple Vision Pro, Apple TV 4K, HomePod, and Apple HomeView, as well as…",
    "address": "One Apple Park Way MS 927-4GC, Cupertino, 95014, United States",
    "phone": "+1 555-0100",
    "website": "https://www.apple.com",
    "executives": [
      {
        "name": "Timothy Donald Cook",
        "title": "Executive Chairman of the Board",
        "age": 66,
        "since": 2026
      },
      {
        "name": "John Ternus",
        "title": "CEO & Director",
        "age": 50,
        "since": 2026
      }
    ]
  },
  "earnings": {
    "latest_release": {
      "date": "2026-11-02",
      "date_type": "official",
      "fiscal_year": 2026,
      "fiscal_quarter": 4,
      "eps_actual": 2.1,
      "eps_forecast": 1.99,
      "eps_surprise_percent": 5.53,
      "revenue_actual": 114480000000.0,
      "revenue_forecast": 113380000000.0,
      "revenue_surprise_percent": 0.97
    },
    "next_release": {
      "date": "2027-02-04",
      "date_type": "tentative",
      "fiscal_year": 2026,
      "fiscal_quarter": null,
      "eps_actual": null,
      "eps_forecast": 2.9,
      "eps_surprise_percent": null,
      "revenue_actual": null,
      "revenue_forecast": 156170000000.0,
      "revenue_surprise_percent": null
    }
  },
  "analyst_consensus": {
    "recommendation": "buy",
    "target_price_mean": 350.33,
    "target_price_high": 425.0,
    "target_price_low": 250.0,
    "upside_percent": 5.31,
    "analysts": 44,
    "buy": 26,
    "hold": 12,
    "sell": 6,
    "last_rating_date": "2026-12-14"
  },
  "technical_summary": [
    {
      "interval": "30 Minutes",
      "summary": "Strong Sell",
      "moving_averages": "Strong Sell",
      "moving_averages_buy": 0,
      "moving_averages_sell": 12,
      "indicators": "Strong Sell",
      "indicators_buy": 0,
      "indicators_sell": 9,
      "as_of": "2026-12-15T14:34:47.697Z"
    },
    {
      "interval": "Hourly",
      "summary": "Strong Sell",
      "moving_averages": "Strong Sell",
      "moving_averages_buy": 0,
      "moving_averages_sell": 12,
      "indicators": "Strong Sell",
      "indicators_buy": 0,
      "indicators_sell": 8,
      "as_of": "2026-12-15T14:34:47.697Z"
    },
    {
      "interval": "5 Hours",
      "summary": "Strong Sell",
      "moving_averages": "Strong Sell",
      "moving_averages_buy": 0,
      "moving_averages_sell": 12,
      "indicators": "Strong Sell",
      "indicators_buy": 0,
      "indicators_sell": 7,
      "as_of": "2026-12-15T14:34:47.697Z"
    }
  ],
  "dividends": [
    {
      "ex_date": "2026-11-12",
      "amount": 0.27,
      "type": "Quarterly",
      "payment_date": "2026-11-16",
      "yield_percent": 0.3037
    },
    {
      "ex_date": "2026-08-10",
      "amount": 0.27,
      "type": "Quarterly",
      "payment_date": "2026-08-13",
      "yield_percent": 0.3447
    },
    {
      "ex_date": "2026-05-11",
      "amount": 0.27,
      "type": "Quarterly",
      "payment_date": "2026-05-14",
      "yield_percent": 0.3682
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Investing.com Stock Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/investing/stocks/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"stock_url": "https://www.investing.com/equities/apple-computer-inc"}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
- [CoinGecko Coin Listings](../../finance/coingecko-coin-listings/) (https://dataguru.cc/apis/coingecko-coin-listings/)
