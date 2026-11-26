# Investing.com Stock Details API: Python example

Get a stock's quote from its Investing.com page, including price, change, volume, market cap, key ratios, company profile, earnings, analyst consensus, technical summary and dividends.

A working Python example for the DataGuru **Investing.com Stock Details API**, a Investing.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/investing-stock-details/
- Documentation: https://dataguru.cc/documentation/investing-stock-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/investing/stocks/details`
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
| `stock_url` | string | yes | Full Investing.com stock URL (e.g. https://www.investing.com/equities/apple-computer-inc). |

## Response

Top-level fields: `url`, `id`, `name`, `short_name`, `symbol`, `isin`, `exchange`, `exchange_full_name`, `country`, `currency`, `is_market_open`, `is_delayed`, `price`, `market_cap`, `price_change_percent`, `key_stats`, `profile`, `earnings`, `analyst_consensus`, `technical_summary`, `dividends`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://example.com/...",
  "id": "1234567890",
  "name": "string",
  "short_name": "string",
  "symbol": "string",
  "isin": "string",
  "exchange": "string",
  "exchange_full_name": "string",
  "country": "string",
  "currency": "USD",
  "is_market_open": false,
  "is_delayed": false,
  "price": {
    "last": 0.0,
    "change": 0.0,
    "change_percent": 0.0,
    "previous_close": 0.0,
    "open": 0.0,
    "day_high": 0.0,
    "day_low": 0.0,
    "fifty_two_week_high": 0.0,
    "fifty_two_week_low": 0.0,
    "bid": 0.0,
    "ask": 0.0,
    "volume": 0,
    "average_volume": 0,
    "last_update": "2026-01-01T12:00:00Z",
    "extended_hours": {
      "session": "pre-market",
      "price": 0.0,
      "change": 0.0,
      "change_percent": 0.0
    }
  },
  "market_cap": 0.0,
  "price_change_percent": {},
  "key_stats": {},
  "profile": {
    "sector": "string",
    "industry": "string",
    "employees": 0,
    "equity_type": "string",
    "description": "string",
    "address": "string",
    "phone": "string",
    "website": "string",
    "executives": [
      {
        "name": "string",
        "title": "string",
        "age": 0,
        "since": 0
      }
    ]
  },
  "earnings": {
    "latest_release": {
      "date": "2026-01-01T12:00:00Z",
      "date_type": "string",
      "fiscal_year": 0,
      "fiscal_quarter": 0,
      "eps_actual": 0.0,
      "eps_forecast": 0.0,
      "eps_surprise_percent": 0.0,
      "revenue_actual": 0.0,
      "revenue_forecast": 0.0,
      "revenue_surprise_percent": 0.0
    },
    "next_release": {
      "date": "2026-01-01T12:00:00Z",
      "date_type": "string",
      "fiscal_year": 0,
      "fiscal_quarter": 0,
      "eps_actual": 0.0,
      "eps_forecast": 0.0,
      "eps_surprise_percent": 0.0,
      "revenue_actual": 0.0,
      "revenue_forecast": 0.0,
      "revenue_surprise_percent": 0.0
    }
  },
  "analyst_consensus": {
    "recommendation": "string",
    "target_price_mean": 0.0,
    "target_price_high": 0.0,
    "target_price_low": 0.0,
    "upside_percent": 0.0,
    "analysts": 0,
    "buy": 0,
    "hold": 0,
    "sell": 0,
    "last_rating_date": "2026-01-01T12:00:00Z"
  },
  "technical_summary": [
    {
      "interval": "string",
      "summary": "string",
      "moving_averages": "string",
      "moving_averages_buy": 0,
      "moving_averages_sell": 0,
      "indicators": "string",
      "indicators_buy": 0,
      "indicators_sell": 0,
      "as_of": "string"
    }
  ],
  "dividends": [
    {
      "ex_date": "2026-01-01T12:00:00Z",
      "amount": 0.0,
      "type": "string",
      "payment_date": "2026-01-01T12:00:00Z",
      "yield_percent": 0.0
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
