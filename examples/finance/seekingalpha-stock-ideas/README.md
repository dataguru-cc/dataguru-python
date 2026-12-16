# Seeking Alpha Stock Ideas API: Python example

Scrape stock ideas and investment strategies from Seeking Alpha including title, author, ticker, stance, summary, date, and URL.

A working Python example for the DataGuru **Seeking Alpha Stock Ideas API**, a Seeking Alpha scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/seekingalpha-stock-ideas/
- Documentation: https://dataguru.cc/documentation/seekingalpha-stock-ideas/
- Endpoint: `POST https://api.dataguru.cc/api/v1/seekingalpha/stock-ideas`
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
| `target` | string | no | Seeking Alpha stock ideas URL or ticker symbol Default: `https://seekingalpha.com/stock-ideas`. |

## Response

Top-level fields: `title`, `author`, `ticker`, `stance`, `summary`, `url`, `publication_date`, `comments_count`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "stock_ideas": [
    {
      "title": "Mosaic: A Brutal Downcycle Is Creating A Long-Term Buying Opportunity",
      "author": "IWA Research",
      "ticker": "MOS",
      "stance": "Bullish",
      "summary": "",
      "url": "https://seekingalpha.com/article/4977911-mosaic-a-brutal-downcycle-is-creating-a-long-term-buying-opportunity#source=section%3Aanalysis%7Csection_asset%3Aheadline%7Curl_first_level%3Astock-ideas",
      "publication_date": "2026-12-15T07:59:51-05:00",
      "comments_count": 0
    },
    {
      "title": "If I Could Only Own 5 Stocks, I'd Buy These",
      "author": "Leo Nelissen",
      "ticker": "TDG",
      "stance": "Bullish",
      "summary": "",
      "url": "https://seekingalpha.com/article/4977525-if-i-could-only-own-5-stocks-id-buy-these#source=section%3Aanalysis%7Csection_asset%3Aheadline%7Curl_first_level%3Astock-ideas",
      "publication_date": "2026-12-15T07:30:00-05:00",
      "comments_count": 0
    },
    {
      "title": "Rio Tinto Is Preparing For Life Beyond Iron Ore (Upgrade)",
      "author": "Kenio Fontes",
      "ticker": "RIO",
      "stance": "Bullish",
      "summary": "",
      "url": "https://seekingalpha.com/article/4977897-rio-tinto-is-preparing-for-life-beyond-iron-ore-upgrade#source=section%3Aanalysis%7Csection_asset%3Aheadline%7Curl_first_level%3Astock-ideas",
      "publication_date": "2026-12-15T07:30:00-05:00",
      "comments_count": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Seeking Alpha Stock Ideas",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/seekingalpha/stock-ideas" \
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
