# DataGuru Python SDK

[![PyPI](https://img.shields.io/pypi/v/dataguru-sdk)](https://pypi.org/project/dataguru-sdk/) [![Python](https://img.shields.io/pypi/pyversions/dataguru-sdk)](https://pypi.org/project/dataguru-sdk/) [![Tests](https://github.com/dataguru-cc/dataguru-python/actions/workflows/tests.yml/badge.svg)](https://github.com/dataguru-cc/dataguru-python/actions/workflows/tests.yml)

The official Python client for [DataGuru](https://dataguru.cc). DataGuru turns websites like Amazon, Walmart, Google, TikTok and 1688 into JSON APIs.

```bash
pip install dataguru-sdk
```

```python
from dataguru import DataGuru

dg = DataGuru(api_key="YOUR_API_KEY")  # or set DATAGURU_API_KEY

product = dg.call(
    "amazon-products-search",
    product_url="https://www.amazon.com/dp/B0CHWRXH8B",
)
print(product["title"], product["price"])
```

Get an API key from the [dashboard](https://dashboard.dataguru.cc). Each call is billed to your balance at the API's listed price. You can browse every API, with its parameters and price, at [dataguru.cc/apis](https://dataguru.cc/apis).

## Examples

The [`examples/`](examples/) folder has a runnable script and a README for every one of the 163 DataGuru APIs, with parameters, response fields, price and a cURL equivalent. They are generated from the live catalog by [`scripts/generate_examples.py`](scripts/generate_examples.py).

Popular ones: [1688 Product Search](examples/e-commerce/1688-product-search/), [1688 Product Details](examples/e-commerce/1688-product-details/), [Amazon Keyword Search](examples/e-commerce/amazon-keyword-search/), [Amazon Product Details](examples/e-commerce/amazon-products-search/), [Walmart Search](examples/e-commerce/walmart-search/), [Shopee Product Details](examples/e-commerce/shopee-product-details/), [Google Search](examples/search-engine/google-search/), [TikTok Profile](examples/social-media/tiktok-profile/), [Zillow Property Details](examples/real-estate/zillow-property-details/), [PDF to JSON](examples/document-processing/pdf-parser/).

| Category | APIs |
| --- | --- |
| Apps & Software | [Capterra Software Details](examples/apps-software/capterra-software-details/), [Capterra Software Search](examples/apps-software/capterra-software-search/), [TrustRadius Software Details](examples/apps-software/trustradius-software-details/), [TrustRadius Software Search](examples/apps-software/trustradius-software-search/) |
| Document Processing | [Bulk Resume Parser](examples/document-processing/resume-parser/), [PDF to JSON](examples/document-processing/pdf-parser/) |
| E-Commerce | [1688 Product Details](examples/e-commerce/1688-product-details/), [1688 Product Search](examples/e-commerce/1688-product-search/), [ASOS Product Details](examples/e-commerce/asos-product-details/), [ASOS Product Search](examples/e-commerce/asos-product-search/), [AliExpress Product Search](examples/e-commerce/aliexpress-product-search/), [Alibaba Product Details](examples/e-commerce/alibaba-product-details/), [Alibaba Product Search](examples/e-commerce/alibaba-product-search/), [Amazon Best Sellers](examples/e-commerce/amazon-bestsellers/), [Amazon Keyword Search](examples/e-commerce/amazon-keyword-search/), [Amazon Product Search](examples/e-commerce/amazon-products-search/), [Best Buy Product Details](examples/e-commerce/bestbuy-product-details/), [Costco Product Details](examples/e-commerce/costco-product-details/), [Etsy Product Details](examples/e-commerce/etsy-product-details/), [Etsy Product Search](examples/e-commerce/etsy-product-search/), [Flipkart Product Details](examples/e-commerce/flipkart-product-details/), [Flipkart Product Search](examples/e-commerce/flipkart-product-search/), [Home Depot Product Details](examples/e-commerce/homedepot-product-details/), [Home Depot Product Search](examples/e-commerce/homedepot-product-search/), [Lazada Product Details](examples/e-commerce/lazada-product-details/), [Lazada Product Search](examples/e-commerce/lazada-product-search/), [Mercado Libre Product Details](examples/e-commerce/mercadolibre-product-details/), [Mercado Libre Product Search](examples/e-commerce/mercadolibre-product-search/), [Shopee Product Details](examples/e-commerce/shopee-product-details/), [Target Product Details](examples/e-commerce/target-product-details/), [Target Product Search](examples/e-commerce/target-product-search/), [TikTok Shop](examples/e-commerce/tiktok-shop/), [Walmart Product Details](examples/e-commerce/walmart-products-details/), [Walmart Search](examples/e-commerce/walmart-search/), [Wayfair Product Details](examples/e-commerce/wayfair-product-details/), [Wayfair Product Search](examples/e-commerce/wayfair-product-search/), [eBay Product Details](examples/e-commerce/ebay-product-details/), [eBay Search](examples/e-commerce/ebay-search/) |
| Finance | [CoinGecko Coin Details](examples/finance/coingecko-coin-details/), [CoinGecko Coin Listings](examples/finance/coingecko-coin-listings/), [CoinMarketCap Coin Details](examples/finance/coinmarketcap-coin-details/), [CoinMarketCap Coin Listings](examples/finance/coinmarketcap-coin-listings/), [Investing.com Market Search](examples/finance/investing-market-search/), [Investing.com Stock Details](examples/finance/investing-stock-details/), [MarketWatch Equity & ETF Quote](examples/finance/marketwatch-equity-etf/), [SEC EDGAR Company Filings](examples/finance/secedgar-company-filings/), [SEC EDGAR Company Search](examples/finance/secedgar-company-search/), [Seeking Alpha Market News](examples/finance/seekingalpha-market-news/), [Seeking Alpha Stock Ideas](examples/finance/seekingalpha-stock-ideas/), [Seeking Alpha Technical & Fundamental Analysis](examples/finance/seekingalpha-analysis/), [TradingView Custom Indicators](examples/finance/tradingview-custom-indicators/), [TradingView Technical & Fundamental Analysis](examples/finance/tradingview-technical-analysis/), [TradingView Trading Strategies](examples/finance/tradingview-trading-strategies/), [Yahoo Finance Equity & ETF Quote](examples/finance/yahoo-finance-equity-etf/), [Yahoo Finance Financial Statements](examples/finance/yahoo-finance-financials/), [Yahoo Finance Valuation & Fundamentals](examples/finance/yahoo-finance-valuation/) |
| Jobs & B2B | [Crunchbase Organization Details](examples/jobs-b2b/crunchbase-organization-details/), [Crunchbase Organization Search](examples/jobs-b2b/crunchbase-organization-search/), [Fiverr Gig Details](examples/jobs-b2b/fiverr-gig-details/), [Fiverr Gig Search](examples/jobs-b2b/fiverr-gig-search/), [Glassdoor Company Interviews](examples/jobs-b2b/glassdoor-company-interviews/), [Glassdoor Company Reviews](examples/jobs-b2b/glassdoor-company-reviews/), [Glassdoor Company Salaries](examples/jobs-b2b/glassdoor-company-salaries/), [Monster Job Details](examples/jobs-b2b/monster-job-details/), [Monster Job Search](examples/jobs-b2b/monster-job-search/), [PitchBook Latest News](examples/jobs-b2b/pitchbook-news-latest/), [PitchBook News Article Details](examples/jobs-b2b/pitchbook-news-details/), [PitchBook Profile Details](examples/jobs-b2b/pitchbook-profile-details/), [PitchBook Profile Search](examples/jobs-b2b/pitchbook-profile-search/), [Upwork Freelancer Details](examples/jobs-b2b/upwork-freelancer-details/), [Upwork Freelancer Search](examples/jobs-b2b/upwork-freelancer-search/), [ZoomInfo Company Search](examples/jobs-b2b/zoominfo-company-search/) |
| Legal | [California Attorneys](examples/legal/california-attorneys/) |
| Real Estate | [Redfin Apartments Search](examples/real-estate/redfin-apartments/), [Redfin Property Details](examples/real-estate/redfin-property-details/), [Redfin Property Search](examples/real-estate/redfin-search/), [Rightmove Estate Agents](examples/real-estate/rightmove-agents/), [Rightmove Property Details](examples/real-estate/rightmove-property-details/), [Rightmove UK Property Search](examples/real-estate/rightmove-search/), [Trulia Property Details](examples/real-estate/trulia-property-details/), [Trulia Real Estate Agents](examples/real-estate/trulia-agents/), [Trulia Real Estate Search](examples/real-estate/trulia-search/), [Zillow Property Details](examples/real-estate/zillow-property-details/), [Zillow Property Search](examples/real-estate/zillow-search/), [Zillow Real Estate Agents](examples/real-estate/zillow-agents/), [Zoopla Property Details](examples/real-estate/zoopla-property-details/), [Zoopla UK Property Search](examples/real-estate/zoopla-search/) |
| Research & Public Records | [Companies House Company Details](examples/research-public-records/companieshouse-company-details/), [Companies House Company Search](examples/research-public-records/companieshouse-company-search/), [CourtListener Opinion Search](examples/research-public-records/courtlistener-opinion-search/), [Google Patents Patent Details](examples/research-public-records/googlepatents-patent-details/), [Google Patents Patent Search](examples/research-public-records/googlepatents-patent-search/), [Google Scholar Article Search](examples/research-public-records/googlescholar-article-search/), [Google Scholar Author Details](examples/research-public-records/googlescholar-author-details/), [Justia Lawyer Details](examples/research-public-records/justia-lawyer-details/), [Justia Lawyer Search](examples/research-public-records/justia-lawyer-search/), [OpenCorporates Company Details](examples/research-public-records/opencorporates-company-details/), [PACER Docket Details](examples/research-public-records/pacer-docket-details/), [PACER Docket Search](examples/research-public-records/pacer-docket-search/), [PubMed Article Details](examples/research-public-records/pubmed-article-details/), [PubMed Article Search](examples/research-public-records/pubmed-article-search/), [arXiv Paper Details](examples/research-public-records/arxiv-paper-details/), [arXiv Paper Search](examples/research-public-records/arxiv-paper-search/) |
| Search Engine | [Brave Web Search](examples/search-engine/brave-web-search/), [Google Images](examples/search-engine/google-images/), [Google News](examples/search-engine/google-news/), [Google Search](examples/search-engine/google-search/), [Google Shopping](examples/search-engine/google-shopping/) |
| Social Media | [Discord Server Details](examples/social-media/discord-server/), [Discord Server Search](examples/social-media/discord-search/), [Instagram Comments](examples/social-media/instagram-comments/), [Instagram Post](examples/social-media/instagram-post/), [Instagram Profile](examples/social-media/instagram-profile/), [Kick Category Directory](examples/social-media/kick-category/), [Kick Stream Details](examples/social-media/kick-stream/), [Kick Streamer Profile](examples/social-media/kick-profile/), [Reddit Comments](examples/social-media/reddit-comments/), [Reddit Post](examples/social-media/reddit-post/), [TikTok Post](examples/social-media/tiktok-post/), [TikTok Profile](examples/social-media/tiktok-profile/), [TikTok Search](examples/social-media/tiktok-search/), [Twitch Channel Profile](examples/social-media/twitch-profile/), [Twitch Game Category](examples/social-media/twitch-category/), [Twitch Live Stream](examples/social-media/twitch-stream/), [X (Twitter) Profile](examples/social-media/x-profile/), [X (Twitter) Search](examples/social-media/x-search/), [X (Twitter) Trends](examples/social-media/x-trends/), [YouTube Channel Details](examples/social-media/youtube-channel/), [YouTube Video Comments](examples/social-media/youtube-comments/), [YouTube Video Details](examples/social-media/youtube-video/) |
| Travel | [Airbnb Hotels Search](examples/travel/airbnb-hotels/), [Airbnb Listing Reviews](examples/travel/airbnb-reviews/), [Airbnb Property Details](examples/travel/airbnb-details/), [Airbnb Search](examples/travel/airbnb-search/), [Booking.com Hotel Details](examples/travel/booking-hotel-details/), [Booking.com Hotel Search](examples/travel/booking-hotel-search/), [DoorDash Restaurant Details](examples/travel/doordash-restaurant-details/), [DoorDash Restaurant Search](examples/travel/doordash-restaurant-search/), [Expedia Hotel Details](examples/travel/expedia-hotel-details/), [Expedia Hotel Search](examples/travel/expedia-hotel-search/), [Google Flights Details](examples/travel/google-flights-details/), [Google Flights Search](examples/travel/google-flights-search/), [Grubhub Restaurant Details](examples/travel/grubhub-restaurant-details/), [Grubhub Restaurant Search](examples/travel/grubhub-restaurant-search/), [Kayak Car Rentals](examples/travel/kayak-cars/), [Kayak Flight Details](examples/travel/kayak-flight-details/), [Kayak Flight Search](examples/travel/kayak-flights-search/), [Kayak Stay Details](examples/travel/kayak-stay-details/), [Kayak Stays Search](examples/travel/kayak-stays-search/), [OpenTable Restaurant Details](examples/travel/opentable-restaurant-details/), [OpenTable Restaurant Search](examples/travel/opentable-restaurant-search/), [Resy Restaurant Details](examples/travel/resy-restaurant-details/), [Resy Restaurant Search](examples/travel/resy-restaurant-search/), [Skyscanner Car Service & Airport Transfers](examples/travel/skyscanner-car-service/), [Skyscanner Flight Details](examples/travel/skyscanner-flight-details/), [Skyscanner Flight Search](examples/travel/skyscanner-flights-search/), [TripAdvisor Attraction Details](examples/travel/tripadvisor-attraction-details/), [TripAdvisor Attraction Search](examples/travel/tripadvisor-attraction-search/), [Uber Eats Restaurant Details](examples/travel/ubereats-restaurant-details/), [Uber Eats Restaurant Search](examples/travel/ubereats-restaurant-search/), [Vrbo Pricing & Availability](examples/travel/vrbo-pricing-availability/), [Vrbo Property Details](examples/travel/vrbo-details/), [Vrbo Vacation Rentals Search](examples/travel/vrbo-search/) |

## Find an API

The catalog is public, so these calls don't need a key.

```python
for api in dg.apis.search("walmart"):
    print(api["slug"], api["pricing"]["customer_price"], [p["name"] for p in api["parameters"]])

details = dg.apis.get("amazon-products-search")   # parameters, pricing, limits, sample_response, docs_url
everything = dg.apis.list(category="E-Commerce")
```

`dg.call()` takes an API's slug (`amazon-products-search`) or its endpoint path (`amazon/products/search`). You can pass parameters as keyword arguments or as a dict. The client checks them against the API's declared parameters before it sends anything.

## Async jobs

Use a job when you don't want to hold a connection open for a slow scrape. Funds are held when you submit and charged only if the job succeeds.

```python
job = dg.jobs.submit("amazon-products-search", {"product_url": "https://www.amazon.com/dp/B0CHWRXH8B"})
data = dg.jobs.wait(job["job_id"])        # polls; raises JobFailedError if it fails

data = dg.jobs.run("amazon-products-search", product_url="...")   # submit + wait
```

## Batches

Upload a CSV with one request per row. Its columns are the API's parameter names.

```python
batch = dg.batches.create("amazon-products-search", "products.csv")
dg.batches.wait(batch["batch_id"])                      # or poll dg.batches.get(...)["progress"]

for row in dg.batches.iter_results(batch["batch_id"]):  # streams JSON Lines
    print(row["status"], row.get("data"))

dg.batches.download(batch["batch_id"], "results.csv")   # json, jsonl or csv summary
dg.batches.cancel(batch["batch_id"])                    # unstarted rows are refunded
```

## Errors

Every error inherits from `dataguru.DataGuruError`. HTTP errors are `APIError` subclasses with `status_code`, `code`, `message`, `details` and `request_id`:

| Exception | When |
|---|---|
| `ValidationError` | 400: a parameter is missing or invalid (see `.details`) |
| `AuthenticationError` | 401/403: the key is missing, invalid or revoked |
| `InsufficientBalanceError` | 402: your balance is too low, so [top up](https://dashboard.dataguru.cc) |
| `NotFoundError` | 404 |
| `RateLimitError` | 429: `.retry_after` gives the wait in seconds |
| `ServerError` | 5xx |
| `JobFailedError` | an async job failed (failed jobs are not billed) |

```python
from dataguru import DataGuru, InsufficientBalanceError, ValidationError

try:
    dg.call("amazon-products-search", product_url="not a url")
except ValidationError as e:
    print(e.details)
```

The client retries read requests (catalog lookups, job and batch status) on 429, 5xx and connection errors. A billed request is retried only when nothing ran: the connection failed before it was sent, or DataGuru's rate limiter turned it away (the client waits for `Retry-After`, up to 60 s). A retry never charges you twice. A 429 passed through from the target site is raised as `RateLimitError` and is not retried.

## Configuration

```python
DataGuru(
    api_key=None,       # default: $DATAGURU_API_KEY
    base_url=None,      # default: $DATAGURU_BASE_URL or https://api.dataguru.cc
    timeout=120.0,      # seconds per HTTP response
    max_retries=2,
)
```

`DataGuru` can be used as a context manager (`with DataGuru() as dg: ...`) and closes its connection pool on exit.

## Links

- Website and API catalog: https://dataguru.cc/apis/
- API documentation: https://dataguru.cc/documentation/
- MCP server for AI assistants (Claude, ChatGPT, Cursor): https://dataguru.cc/mcp/
- Dashboard and API keys: https://dashboard.dataguru.cc
- Support: support@dataguru.cc

Requires Python 3.9+. Released under the MIT license.
