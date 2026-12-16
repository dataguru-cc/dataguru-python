# TradingView Custom Indicators API: Python example

Scrape community custom indicators from TradingView including title, author, badge, description, publish date, boosts, and preview image.

A working Python example for the DataGuru **TradingView Custom Indicators API**, a TradingView scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tradingview-custom-indicators/
- Documentation: https://dataguru.cc/documentation/tradingview-custom-indicators/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/indicators`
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
| `url` | string | no | TradingView indicators directory or specific indicator URL Default: `https://www.tradingview.com/scripts/indicators/`. |

## Response

Top-level fields: `title`, `author`, `badge`, `summary`, `url`, `publication_date`, `boosts`, `comments_count`, `preview_image`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "custom_indicators": [
    {
      "title": "Ehlers Fractal Integrity Trail [SchizoQuant]",
      "author": "SchizoQuant",
      "badge": "Indicator",
      "summary": "🟣Ehlers Fractal Integrity Trail is an adaptive trend-following indicator built around John Ehlers' Fractal Adaptive Moving Average (FRAMA), tracking-error-based defensive boundaries, and structural reversal confirmation. Rather than relying on conventional moving-average crossovers, the indicator evaluates price roughness to adjust filtering sensitivity. It combines fractal dimension analysis…",
      "url": "https://www.tradingview.com/script/BssuTLg0-Ehlers-Fractal-Integrity-Trail-SchizoQuant/",
      "publication_date": "2026-12-14T08:50:42.000Z",
      "boosts": 140,
      "comments_count": 4,
      "preview_image": "https://s3.tradingview.com/b/BssuTLg0_mid.png?v=1797249084"
    },
    {
      "title": "Apex Sniper PRO V3",
      "author": "Aashu_Analytics",
      "badge": "Indicator",
      "summary": "# 🚀 Apex Sniper PRO V3 | Smart Money Concepts (SMC), Liquidity Sweeps, BOS & Auto Entry/SL/TP **Apex Sniper PRO V3** is a Pine Script v6 trading indicator designed to help traders identify potential market reversals and continuation opportunities using Smart Money Concepts (SMC) and liquidity-based market structure. Instead of filling your chart with unnecessary drawings and multiple indicators…",
      "url": "https://www.tradingview.com/script/2zCuJSdl-Apex-Sniper-PRO-V3/",
      "publication_date": "2026-12-13T17:40:45.000Z",
      "boosts": 26,
      "comments_count": 0,
      "preview_image": "https://s3.tradingview.com/2/2zCuJSdl_mid.png?v=1797244509"
    },
    {
      "title": "Value Zone Trend [QuantAlgo]",
      "author": "QuantAlgo",
      "badge": "Indicator",
      "summary": "🟢 Overview The Value Zone Trend is a trend-following indicator that reads the trend from initiative volume: the volume that carries price out of the zone where the market has recently accepted value. It helps traders follow trends backed by buyers or sellers acting beyond value, and spot when price has returned to balance, across every timeframe and market. 🟢 How It Works The indicator is built…",
      "url": "https://www.tradingview.com/script/2fWLVhrL-Value-Zone-Trend-QuantAlgo/",
      "publication_date": "2026-12-11T13:19:56.000Z",
      "boosts": 464,
      "comments_count": 1,
      "preview_image": "https://s3.tradingview.com/2/2fWLVhrL_mid.png?v=1797000996"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TradingView Custom Indicators",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tradingview/indicators" \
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
