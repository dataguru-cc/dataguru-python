# Amazon Category Listings API: Python example

List the products Amazon features on a category page from a browse node id or category URL, with ASINs, titles, prices, ratings, images and product URLs.

A working Python example for the DataGuru **Amazon Category Listings API**, a Amazon scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/amazon-category-listings/
- Documentation: https://dataguru.cc/documentation/amazon-category-listings/
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/categories/listings`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `category` | string | yes | Browse node id (e.g. 172282) or amazon.com category URL such as https://www.amazon.com/gp/browse.html?node=172282. |
| `limit` | integer | no | Maximum number of products to return (1-50). Default: `10`. |

## Response

Top-level fields: `category_id`, `node_id`, `name`, `category_url`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "category_id": "1234567890",
  "node_id": "1234567890",
  "name": "string",
  "category_url": "https://example.com/...",
  "returned_results": 0,
  "results": [
    {
      "position": 0,
      "asin": "string",
      "title": "string",
      "url": "https://example.com/...",
      "image": "string",
      "price": "string",
      "list_price": "string",
      "rating": "string",
      "reviews_count": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Category Listings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/categories/listings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "172282", "limit": 10}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
