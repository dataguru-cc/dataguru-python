# 1688 Product Search API: Python example

Search 1688.com wholesale offers by keyword and get products with wholesale prices, MOQ, transaction volumes, repeat purchase rates, seller locations, and trust badges.

A working Python example for the DataGuru **1688 Product Search API**, a 1688 scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/1688-product-search/
- Documentation: https://dataguru.cc/documentation/1688-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/1688/products/search`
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
| `limit` | integer | no | Number of search results to return (1-100). One search page holds about 20; larger limits read the following pages. Default: `20`. |
| `location` | string | no | Two-letter country code for proxy routing (default CN). |
| `page` | integer | no | Page number for pagination. Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "手机壳" or "t shirt" |

## Response

Top-level fields: `query`, `total_results`, `total_found`, `returned_results`, `returned_count`, `filter_tags`, `products`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "手机壳",
  "total_results": 19,
  "total_found": 19,
  "returned_results": 19,
  "returned_count": 19,
  "filter_tags": [
    "产品",
    "找工厂",
    "综合",
    "销量",
    "价格"
  ],
  "products": [
    {
      "offer_id": "927875250705",
      "title": "跨境适用于苹果18promax手机壳磁吸16e防摔磨砂 iphone17pm保护套 跨境适用于苹果18promax手机壳磁吸16e防摔磨砂 iphone17pm保护套",
      "price": 6.65,
      "currency": "CNY",
      "sales_volume": "成交3000+笔",
      "repeat_purchase_rate": "复购率: 37%",
      "location": "佛山市",
      "tags": [
        "深度验厂"
      ],
      "image": "https://cbu01.alicdn.com/img/ibank/O1CN01zrqVrk1nbye1GPiPy_!!2850655109-0-cib.jpg_270x270xzq60.jpg",
      "url": "https://detail.1688.com/offer/927875250705.html",
      "mobile_url": "https://m.1688.com/offer/927875250705.html"
    },
    {
      "offer_id": "951582449859",
      "title": "苹果17新款创意iPhone炫彩轻奢磁吸手机壳可切换背板全包三合一 苹果17新款创意iPhone炫彩轻奢磁吸 手机 壳 可切换背板全包三合一",
      "price": 24.7,
      "currency": "CNY",
      "sales_volume": "成交28笔",
      "repeat_purchase_rate": "复购率: 11%",
      "location": "广州市",
      "tags": [
        "深度验厂",
        "深度验商"
      ],
      "image": "https://cbu01.alicdn.com/img/ibank/O1CN01YEM3lk1g8w9NL6zBR_!!2207574064098-0-cib.jpg_270x270xzq60.jpg",
      "url": "https://detail.1688.com/offer/951582449859.html",
      "mobile_url": "https://m.1688.com/offer/951582449859.html"
    },
    {
      "offer_id": "672929783458",
      "title": "适用苹果18promax透明手机壳iphone17tpu防摔16太空全包13保护套 适用苹果18promax透明 手机壳 iphone17tpu防摔16太空全包13保护套",
      "price": 0.76,
      "currency": "CNY",
      "sales_volume": "成交12万+笔",
      "repeat_purchase_rate": "复购率: 12%",
      "location": "广州市",
      "tags": [
        "8年",
        "深度验厂"
      ],
      "image": "https://cbu01.alicdn.com/img/ibank/O1CN01UxXIwH1nJC0Vepo8t_!!2206457435068-0-cib.jpg_270x270xzq60.jpg",
      "url": "https://detail.1688.com/offer/672929783458.html",
      "mobile_url": "https://m.1688.com/offer/672929783458.html"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "1688 Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/1688/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "手机壳"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
