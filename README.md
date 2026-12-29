# DataGuru Python SDK

[![PyPI](https://img.shields.io/pypi/v/dataguru-sdk)](https://pypi.org/project/dataguru-sdk/) [![Python](https://img.shields.io/pypi/pyversions/dataguru-sdk)](https://pypi.org/project/dataguru-sdk/) [![Tests](https://github.com/dataguru-cc/dataguru-python/actions/workflows/tests.yml/badge.svg)](https://github.com/dataguru-cc/dataguru-python/actions/workflows/tests.yml) [![Docs](https://readthedocs.org/projects/dataguru-python/badge/?version=latest)](https://dataguru-python.readthedocs.io/)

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

The [`examples/`](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/) folder has a runnable script and a README for every one of the 163 DataGuru APIs, with parameters, response fields, price and a cURL equivalent. They are generated from the live catalog by [`scripts/generate_examples.py`](https://github.com/dataguru-cc/dataguru-python/blob/main/scripts/generate_examples.py).

Popular ones: [1688 Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/1688-product-search/), [1688 Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/1688-product-details/), [Amazon Keyword Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-keyword-search/), [Amazon Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-products-search/), [Walmart Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/walmart-search/), [Shopee Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/shopee-product-details/), [Google Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/google-search/), [TikTok Profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/tiktok-profile/), [Zillow Property Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zillow-property-details/), [PDF to JSON](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/document-processing/pdf-parser/).

| Category | APIs |
| --- | --- |
| Apps & Software | [Capterra Software Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/capterra-software-details/), [Capterra Software Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/capterra-software-search/), [TrustRadius Software Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/trustradius-software-details/), [TrustRadius Software Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/trustradius-software-search/) |
| Document Processing | [Bulk Resume Parser](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/document-processing/resume-parser/), [PDF to JSON](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/document-processing/pdf-parser/) |
| E-Commerce | [1688 Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/1688-product-details/), [1688 Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/1688-product-search/), [ASOS Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/asos-product-details/), [ASOS Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/asos-product-search/), [AliExpress Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/aliexpress-product-search/), [Alibaba Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/alibaba-product-details/), [Alibaba Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/alibaba-product-search/), [Amazon Best Sellers](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-bestsellers/), [Amazon Keyword Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-keyword-search/), [Amazon Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-products-search/), [Best Buy Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/bestbuy-product-details/), [Costco Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/costco-product-details/), [Etsy Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/etsy-product-details/), [Etsy Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/etsy-product-search/), [Flipkart Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/flipkart-product-details/), [Flipkart Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/flipkart-product-search/), [Home Depot Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/homedepot-product-details/), [Home Depot Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/homedepot-product-search/), [Lazada Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/lazada-product-details/), [Lazada Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/lazada-product-search/), [Mercado Libre Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/mercadolibre-product-details/), [Mercado Libre Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/mercadolibre-product-search/), [Shopee Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/shopee-product-details/), [Target Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/target-product-details/), [Target Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/target-product-search/), [TikTok Shop](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/tiktok-shop/), [Walmart Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/walmart-products-details/), [Walmart Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/walmart-search/), [Wayfair Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/wayfair-product-details/), [Wayfair Product Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/wayfair-product-search/), [eBay Product Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/ebay-product-details/), [eBay Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/ebay-search/) |
| Finance | [CoinGecko Coin Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/coingecko-coin-details/), [CoinGecko Coin Listings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/coingecko-coin-listings/), [CoinMarketCap Coin Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/coinmarketcap-coin-details/), [CoinMarketCap Coin Listings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/coinmarketcap-coin-listings/), [Investing.com Market Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/investing-market-search/), [Investing.com Stock Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/investing-stock-details/), [MarketWatch Equity & ETF Quote](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/marketwatch-equity-etf/), [SEC EDGAR Company Filings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/secedgar-company-filings/), [SEC EDGAR Company Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/secedgar-company-search/), [Seeking Alpha Market News](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/seekingalpha-market-news/), [Seeking Alpha Stock Ideas](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/seekingalpha-stock-ideas/), [Seeking Alpha Technical & Fundamental Analysis](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/seekingalpha-analysis/), [TradingView Custom Indicators](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/tradingview-custom-indicators/), [TradingView Technical & Fundamental Analysis](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/tradingview-technical-analysis/), [TradingView Trading Strategies](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/tradingview-trading-strategies/), [Yahoo Finance Equity & ETF Quote](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/yahoo-finance-equity-etf/), [Yahoo Finance Financial Statements](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/yahoo-finance-financials/), [Yahoo Finance Valuation & Fundamentals](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/yahoo-finance-valuation/) |
| Jobs & B2B | [Crunchbase Organization Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/crunchbase-organization-details/), [Crunchbase Organization Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/crunchbase-organization-search/), [Fiverr Gig Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/fiverr-gig-details/), [Fiverr Gig Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/fiverr-gig-search/), [Glassdoor Company Interviews](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/glassdoor-company-interviews/), [Glassdoor Company Reviews](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/glassdoor-company-reviews/), [Glassdoor Company Salaries](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/glassdoor-company-salaries/), [Monster Job Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/monster-job-details/), [Monster Job Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/monster-job-search/), [PitchBook Latest News](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/pitchbook-news-latest/), [PitchBook News Article Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/pitchbook-news-details/), [PitchBook Profile Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/pitchbook-profile-details/), [PitchBook Profile Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/pitchbook-profile-search/), [Upwork Freelancer Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/upwork-freelancer-details/), [Upwork Freelancer Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/upwork-freelancer-search/), [ZoomInfo Company Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/zoominfo-company-search/) |
| Legal | [California Attorneys](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/legal/california-attorneys/) |
| Real Estate | [Redfin Apartments Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/redfin-apartments/), [Redfin Property Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/redfin-property-details/), [Redfin Property Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/redfin-search/), [Rightmove Estate Agents](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/rightmove-agents/), [Rightmove Property Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/rightmove-property-details/), [Rightmove UK Property Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/rightmove-search/), [Trulia Property Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/trulia-property-details/), [Trulia Real Estate Agents](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/trulia-agents/), [Trulia Real Estate Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/trulia-search/), [Zillow Property Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zillow-property-details/), [Zillow Property Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zillow-search/), [Zillow Real Estate Agents](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zillow-agents/), [Zoopla Property Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zoopla-property-details/), [Zoopla UK Property Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zoopla-search/) |
| Research & Public Records | [Companies House Company Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/companieshouse-company-details/), [Companies House Company Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/companieshouse-company-search/), [CourtListener Opinion Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/courtlistener-opinion-search/), [Google Patents Patent Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/googlepatents-patent-details/), [Google Patents Patent Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/googlepatents-patent-search/), [Google Scholar Article Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/googlescholar-article-search/), [Google Scholar Author Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/googlescholar-author-details/), [Justia Lawyer Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/justia-lawyer-details/), [Justia Lawyer Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/justia-lawyer-search/), [OpenCorporates Company Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/opencorporates-company-details/), [PACER Docket Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/pacer-docket-details/), [PACER Docket Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/pacer-docket-search/), [PubMed Article Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/pubmed-article-details/), [PubMed Article Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/pubmed-article-search/), [arXiv Paper Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/arxiv-paper-details/), [arXiv Paper Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/arxiv-paper-search/) |
| Search Engine | [Brave Web Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/brave-web-search/), [Google Images](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/google-images/), [Google News](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/google-news/), [Google Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/google-search/), [Google Shopping](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/google-shopping/) |
| Social Media | [Discord Server Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/discord-server/), [Discord Server Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/discord-search/), [Instagram Comments](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/instagram-comments/), [Instagram Post](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/instagram-post/), [Instagram Profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/instagram-profile/), [Kick Category Directory](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/kick-category/), [Kick Stream Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/kick-stream/), [Kick Streamer Profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/kick-profile/), [Reddit Comments](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/reddit-comments/), [Reddit Post](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/reddit-post/), [TikTok Post](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/tiktok-post/), [TikTok Profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/tiktok-profile/), [TikTok Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/tiktok-search/), [Twitch Channel Profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/twitch-profile/), [Twitch Game Category](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/twitch-category/), [Twitch Live Stream](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/twitch-stream/), [X (Twitter) Profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/x-profile/), [X (Twitter) Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/x-search/), [X (Twitter) Trends](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/x-trends/), [YouTube Channel Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/youtube-channel/), [YouTube Video Comments](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/youtube-comments/), [YouTube Video Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/social-media/youtube-video/) |
| Travel | [Airbnb Hotels Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/airbnb-hotels/), [Airbnb Listing Reviews](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/airbnb-reviews/), [Airbnb Property Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/airbnb-details/), [Airbnb Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/airbnb-search/), [Booking.com Hotel Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/booking-hotel-details/), [Booking.com Hotel Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/booking-hotel-search/), [DoorDash Restaurant Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/doordash-restaurant-details/), [DoorDash Restaurant Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/doordash-restaurant-search/), [Expedia Hotel Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/expedia-hotel-details/), [Expedia Hotel Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/expedia-hotel-search/), [Google Flights Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/google-flights-details/), [Google Flights Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/google-flights-search/), [Grubhub Restaurant Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/grubhub-restaurant-details/), [Grubhub Restaurant Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/grubhub-restaurant-search/), [Kayak Car Rentals](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-cars/), [Kayak Flight Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-flight-details/), [Kayak Flight Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-flights-search/), [Kayak Stay Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-stay-details/), [Kayak Stays Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-stays-search/), [OpenTable Restaurant Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/opentable-restaurant-details/), [OpenTable Restaurant Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/opentable-restaurant-search/), [Resy Restaurant Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/resy-restaurant-details/), [Resy Restaurant Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/resy-restaurant-search/), [Skyscanner Car Service & Airport Transfers](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/skyscanner-car-service/), [Skyscanner Flight Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/skyscanner-flight-details/), [Skyscanner Flight Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/skyscanner-flights-search/), [TripAdvisor Attraction Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/tripadvisor-attraction-details/), [TripAdvisor Attraction Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/tripadvisor-attraction-search/), [Uber Eats Restaurant Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/ubereats-restaurant-details/), [Uber Eats Restaurant Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/ubereats-restaurant-search/), [Vrbo Pricing & Availability](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/vrbo-pricing-availability/), [Vrbo Property Details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/vrbo-details/), [Vrbo Vacation Rentals Search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/vrbo-search/) |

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

The client retries read requests (catalog lookups, job and batch status) on 429, 5xx and connection errors. A billed request is retried only when nothing ran: the connection failed before it was sent, or DataGuru's rate limiter turned it away (the client waits for `Retry-After`, up to 60 s). It also retries when a slow request is still running after 90 seconds (`STILL_PROCESSING`): the retry collects the result, and you are charged only when it is delivered. A retry never charges you twice. A 429 passed through from the target site is raised as `RateLimitError` and is not retried.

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

## Scraper APIs by website

Each website also has its own repo with examples in four styles (DataGuru SDK, `requests`, `asyncio` + `httpx` and Scrapy) for all of its APIs:

| Website | APIs | Repo |
| --- | --- | --- |
| 1688 | 2 | [1688-scraper-api](https://github.com/dataguru-cc/1688-scraper-api) |
| Airbnb | 4 | [airbnb-scraper-api](https://github.com/dataguru-cc/airbnb-scraper-api) |
| Alibaba | 2 | [alibaba-scraper-api](https://github.com/dataguru-cc/alibaba-scraper-api) |
| AliExpress | 1 | [aliexpress-scraper-api](https://github.com/dataguru-cc/aliexpress-scraper-api) |
| Amazon | 3 | [amazon-scraper-api](https://github.com/dataguru-cc/amazon-scraper-api) |
| arXiv | 2 | [arxiv-scraper-api](https://github.com/dataguru-cc/arxiv-scraper-api) |
| ASOS | 2 | [asos-scraper-api](https://github.com/dataguru-cc/asos-scraper-api) |
| Best Buy | 1 | [best-buy-scraper-api](https://github.com/dataguru-cc/best-buy-scraper-api) |
| Booking.com | 2 | [booking-scraper-api](https://github.com/dataguru-cc/booking-scraper-api) |
| Brave Search | 1 | [brave-search-scraper-api](https://github.com/dataguru-cc/brave-search-scraper-api) |
| CA State Bar | 1 | [california-state-bar-scraper-api](https://github.com/dataguru-cc/california-state-bar-scraper-api) |
| Capterra | 2 | [capterra-scraper-api](https://github.com/dataguru-cc/capterra-scraper-api) |
| CoinGecko | 2 | [coingecko-scraper-api](https://github.com/dataguru-cc/coingecko-scraper-api) |
| CoinMarketCap | 2 | [coinmarketcap-scraper-api](https://github.com/dataguru-cc/coinmarketcap-scraper-api) |
| Companies House | 2 | [companies-house-scraper-api](https://github.com/dataguru-cc/companies-house-scraper-api) |
| Costco | 1 | [costco-scraper-api](https://github.com/dataguru-cc/costco-scraper-api) |
| CourtListener | 1 | [courtlistener-scraper-api](https://github.com/dataguru-cc/courtlistener-scraper-api) |
| Crunchbase | 2 | [crunchbase-scraper-api](https://github.com/dataguru-cc/crunchbase-scraper-api) |
| Discord | 2 | [discord-scraper-api](https://github.com/dataguru-cc/discord-scraper-api) |
| DoorDash | 2 | [doordash-scraper-api](https://github.com/dataguru-cc/doordash-scraper-api) |
| eBay | 2 | [ebay-scraper-api](https://github.com/dataguru-cc/ebay-scraper-api) |
| Etsy | 2 | [etsy-scraper-api](https://github.com/dataguru-cc/etsy-scraper-api) |
| Expedia | 2 | [expedia-scraper-api](https://github.com/dataguru-cc/expedia-scraper-api) |
| Fiverr | 2 | [fiverr-scraper-api](https://github.com/dataguru-cc/fiverr-scraper-api) |
| Flipkart | 2 | [flipkart-scraper-api](https://github.com/dataguru-cc/flipkart-scraper-api) |
| Glassdoor | 3 | [glassdoor-scraper-api](https://github.com/dataguru-cc/glassdoor-scraper-api) |
| Google Flights | 2 | [google-flights-scraper-api](https://github.com/dataguru-cc/google-flights-scraper-api) |
| Google Patents | 2 | [google-patents-scraper-api](https://github.com/dataguru-cc/google-patents-scraper-api) |
| Google Scholar | 2 | [google-scholar-scraper-api](https://github.com/dataguru-cc/google-scholar-scraper-api) |
| Google Search | 4 | [google-search-scraper-api](https://github.com/dataguru-cc/google-search-scraper-api) |
| Grubhub | 2 | [grubhub-scraper-api](https://github.com/dataguru-cc/grubhub-scraper-api) |
| Home Depot | 2 | [home-depot-scraper-api](https://github.com/dataguru-cc/home-depot-scraper-api) |
| Instagram | 3 | [instagram-scraper-api](https://github.com/dataguru-cc/instagram-scraper-api) |
| Investing.com | 2 | [investing-com-scraper-api](https://github.com/dataguru-cc/investing-com-scraper-api) |
| Justia | 2 | [justia-scraper-api](https://github.com/dataguru-cc/justia-scraper-api) |
| Kayak | 5 | [kayak-scraper-api](https://github.com/dataguru-cc/kayak-scraper-api) |
| Kick | 3 | [kick-scraper-api](https://github.com/dataguru-cc/kick-scraper-api) |
| Lazada | 2 | [lazada-scraper-api](https://github.com/dataguru-cc/lazada-scraper-api) |
| MarketWatch | 1 | [marketwatch-scraper-api](https://github.com/dataguru-cc/marketwatch-scraper-api) |
| Mercado Libre | 2 | [mercado-libre-scraper-api](https://github.com/dataguru-cc/mercado-libre-scraper-api) |
| Monster | 2 | [monster-scraper-api](https://github.com/dataguru-cc/monster-scraper-api) |
| OpenCorporates | 1 | [opencorporates-scraper-api](https://github.com/dataguru-cc/opencorporates-scraper-api) |
| OpenTable | 2 | [opentable-scraper-api](https://github.com/dataguru-cc/opentable-scraper-api) |
| PACER | 2 | [pacer-scraper-api](https://github.com/dataguru-cc/pacer-scraper-api) |
| PitchBook | 4 | [pitchbook-scraper-api](https://github.com/dataguru-cc/pitchbook-scraper-api) |
| PubMed | 2 | [pubmed-scraper-api](https://github.com/dataguru-cc/pubmed-scraper-api) |
| Reddit | 2 | [reddit-scraper-api](https://github.com/dataguru-cc/reddit-scraper-api) |
| Redfin | 3 | [redfin-scraper-api](https://github.com/dataguru-cc/redfin-scraper-api) |
| Resy | 2 | [resy-scraper-api](https://github.com/dataguru-cc/resy-scraper-api) |
| Rightmove | 3 | [rightmove-scraper-api](https://github.com/dataguru-cc/rightmove-scraper-api) |
| SEC EDGAR | 2 | [sec-edgar-scraper-api](https://github.com/dataguru-cc/sec-edgar-scraper-api) |
| Seeking Alpha | 3 | [seeking-alpha-scraper-api](https://github.com/dataguru-cc/seeking-alpha-scraper-api) |
| Shopee | 1 | [shopee-scraper-api](https://github.com/dataguru-cc/shopee-scraper-api) |
| Skyscanner | 3 | [skyscanner-scraper-api](https://github.com/dataguru-cc/skyscanner-scraper-api) |
| Target | 2 | [target-scraper-api](https://github.com/dataguru-cc/target-scraper-api) |
| TikTok | 4 | [tiktok-scraper-api](https://github.com/dataguru-cc/tiktok-scraper-api) |
| TradingView | 3 | [tradingview-scraper-api](https://github.com/dataguru-cc/tradingview-scraper-api) |
| TripAdvisor | 2 | [tripadvisor-scraper-api](https://github.com/dataguru-cc/tripadvisor-scraper-api) |
| Trulia | 3 | [trulia-scraper-api](https://github.com/dataguru-cc/trulia-scraper-api) |
| TrustRadius | 2 | [trustradius-scraper-api](https://github.com/dataguru-cc/trustradius-scraper-api) |
| Twitch | 3 | [twitch-scraper-api](https://github.com/dataguru-cc/twitch-scraper-api) |
| Uber Eats | 2 | [uber-eats-scraper-api](https://github.com/dataguru-cc/uber-eats-scraper-api) |
| Upwork | 2 | [upwork-scraper-api](https://github.com/dataguru-cc/upwork-scraper-api) |
| Vrbo | 3 | [vrbo-scraper-api](https://github.com/dataguru-cc/vrbo-scraper-api) |
| Walmart | 2 | [walmart-scraper-api](https://github.com/dataguru-cc/walmart-scraper-api) |
| Wayfair | 2 | [wayfair-scraper-api](https://github.com/dataguru-cc/wayfair-scraper-api) |
| X (Twitter) | 3 | [twitter-scraper-api](https://github.com/dataguru-cc/twitter-scraper-api) |
| Yahoo Finance | 3 | [yahoo-finance-scraper-api](https://github.com/dataguru-cc/yahoo-finance-scraper-api) |
| YouTube | 3 | [youtube-scraper-api](https://github.com/dataguru-cc/youtube-scraper-api) |
| Zillow | 3 | [zillow-scraper-api](https://github.com/dataguru-cc/zillow-scraper-api) |
| ZoomInfo | 1 | [zoominfo-scraper-api](https://github.com/dataguru-cc/zoominfo-scraper-api) |
| Zoopla | 2 | [zoopla-scraper-api](https://github.com/dataguru-cc/zoopla-scraper-api) |

## Links

- Website and API catalog: https://dataguru.cc/apis/
- SDK documentation and examples: https://dataguru-python.readthedocs.io/
- API documentation: https://dataguru.cc/documentation/
- MCP server for AI assistants (Claude, ChatGPT, Cursor): https://dataguru.cc/mcp/
- Dashboard and API keys: https://dashboard.dataguru.cc
- Support: support@dataguru.cc

Requires Python 3.9+. Released under the MIT license.
