# TradingView Trading Strategies API: Python example

Scrape community trading strategies from TradingView including title, author, badge, description, publish date, boosts, and preview image.

A working Python example for the DataGuru **TradingView Trading Strategies API**, a TradingView scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tradingview-trading-strategies/
- Documentation: https://dataguru.cc/documentation/tradingview-trading-strategies/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/strategies`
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
| `url` | string | no | TradingView strategies directory or specific strategy URL Default: `https://www.tradingview.com/scripts/strategies/`. |

## Response

Top-level fields: `title`, `author`, `badge`, `summary`, `url`, `publication_date`, `boosts`, `comments_count`, `preview_image`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "trading_strategies": [
    {
      "title": "string",
      "author": "string",
      "badge": "string",
      "summary": "string",
      "url": "https://example.com/...",
      "publication_date": "2026-01-01T12:00:00Z",
      "boosts": 0,
      "comments_count": 0,
      "preview_image": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TradingView Trading Strategies",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tradingview/strategies" \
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
