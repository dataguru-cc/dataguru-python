# SHEIN Product Search API: Python example

Search SHEIN products by keyword and get titles, prices, ratings, categories, images, and product URLs.

A working Python example for the DataGuru **SHEIN Product Search API**, a SHEIN scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/shein-product-search/
- Documentation: https://dataguru.cc/documentation/shein-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/shein/products/search`
- Price: $0.0015 per successful request ($1.50 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Number of products to return (up to 20). Default: `20`. |
| `location` | string | no | Two-letter country code used for geolocation (default US). |
| `query` | string | yes | Search keywords, e.g. "dress" or "sneakers" |

## Response

Top-level fields: `query`, `location`, `search_url`, `returned_results`, `results`, `error`, `total_results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "dress",
  "location": "US",
  "search_url": "https://www.shein.com/pdsearch/dress/",
  "total_results": 21537,
  "returned_results": 20,
  "results": [
    {
      "position": 1,
      "product_id": "456870836",
      "title": "Solid Color Batwing Sleeve Patchwork Lightweight Semi-Sheer Elegant Party Dress, 2-In-1/Deconstructed Style, Suitable For Evening Gala, Date, Vacat...",
      "url": "https://us.shein.com/Solid-Color-Batwing-Sleeve-Patchwork-Lightweight-Semi-Sheer-Elegant-Party-Dress-2-In-1-Deconstructed-Style-Suitable-For-Evening-Gala-Date-Vacation-Back-To-School-Birthday-Party-Daily-Wear-First-Day-Of-School-p-456870836.html",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/06/11/c5/178114722328c56fa19df254427c1d22f0762510bd_thumbnail_405x552.jpg",
      "category": "Women Mini Dresses",
      "price": 46.15,
      "currency": "USD",
      "availability": "InStock",
      "condition": "NewCondition",
      "seller": "SHEIN",
      "rating": 4.74,
      "rating_count": 1001,
      "review_count": 1001
    },
    {
      "position": 2,
      "product_id": "506983167",
      "title": "Aloruh Vintage Sexy Boho New Chinese Style Brown Chinese Frog Button Print Mesh Bodycon Mini Dress Club Night Out Date Night Night Summer",
      "url": "https://us.shein.com/Aloruh-Vintage-Sexy-Boho-New-Chinese-Style-Brown-Chinese-Frog-Button-Print-Mesh-Bodycon-Mini-Dress-Club-Night-Out-Date-Night-Night-Summer-p-506983167.html",
      "image": "https://img.ltwebstatic.com/v4/j/pi/2026/06/22/cf/178210943857ac1eb0189938b6fefdaebb353e3112_thumbnail_405x552.jpg",
      "category": "Women Mini Dresses",
      "price": 59.55,
      "currency": "USD",
      "availability": "InStock",
      "condition": "NewCondition",
      "seller": "SHEIN",
      "rating": 4.61,
      "rating_count": 67,
      "review_count": 67
    },
    {
      "position": 3,
      "product_id": "579548444",
      "title": "Women's Fashion Fitted Short Satin Long Sleeve Dress, With Collar And Unique Pleated Wrap Hem, Suitable For Elegant Evening Events",
      "url": "https://us.shein.com/Women-s-Fashion-Fitted-Short-Satin-Long-Sleeve-Dress-With-Collar-And-Unique-Pleated-Wrap-Hem-Suitable-For-Elegant-Evening-Events-p-579548444.html",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/10/29/38/1793243681850ff6af851a57f934e43c0fefbcaa25_thumbnail_405x552.jpg",
      "category": "Women Short Dresses",
      "price": 95.22,
      "currency": "USD",
      "availability": "InStock",
      "condition": "NewCondition",
      "seller": "SHEIN",
      "rating": 4.19,
      "rating_count": 46,
      "review_count": 46
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "SHEIN Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/shein/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "dress"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
