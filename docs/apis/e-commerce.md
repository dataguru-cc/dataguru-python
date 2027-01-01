# E-Commerce APIs

Python examples for DataGuru's e-commerce APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## 1688 Product Details API

Get maximum detailed wholesale product data from a 1688.com offer URL including tiered wholesale price ladders, MOQ, full specifications, SKU variation matrix, supplier profile, and high-res media gallery.

- API page: [https://dataguru.cc/apis/1688-product-details/](https://dataguru.cc/apis/1688-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/1688/products/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/e-commerce/1688-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/1688-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "1688-product-details",
            product_url="https://detail.1688.com/offer/940552377308.html",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code for proxy routing (default CN). |
| `product_url` | string | yes | Full 1688 offer URL (e.g. https://detail.1688.com/offer/896192389922.html). |

## 1688 Product Search API

Search 1688.com wholesale offers by keyword and get products with wholesale prices, transaction volumes, repeat purchase rates, seller locations, and trust badges.

- API page: [https://dataguru.cc/apis/1688-product-search/](https://dataguru.cc/apis/1688-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/1688/products/search`
- Price: $0.0006 per request ($0.60 per 1,000)
- Example: [examples/e-commerce/1688-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/1688-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "1688-product-search",
            query="手机壳",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Number of search results to return (1-100). One search page holds about 20; larger limits read the following pages. Default: `20`. |
| `location` | string | no | Two-letter country code for proxy routing (default CN). |
| `page` | integer | no | Page number for pagination. Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "手机壳" or "t shirt" |

## ASOS Product Details API

Get product details from an ASOS product URL, including price and discount, stock per size, colour, description, fit and care information, materials, ratings and recent reviews, and images.

- API page: [https://dataguru.cc/apis/asos-product-details/](https://dataguru.cc/apis/asos-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/asos/products/details`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Example: [examples/e-commerce/asos-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/asos-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "asos-product-details",
            product_url="https://www.asos.com/us/collusion/collusion-wide-leg-chambray-denim-jeans-in-rinse-wash/prd/210425806",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code of the ASOS store to read prices and stock from (default US). Supported: US, GB, AU, FR, DE, AT, IT, ES, NL, SE, DK, PL, PR. |
| `product_url` | string | yes | Full ASOS product URL (e.g. https://www.asos.com/us/collusion/collusion-wide-leg-chambray-denim-jeans-in-rinse-wash/prd/210425806). |

## ASOS Product Search API

Search ASOS by keyword and get matching fashion products with titles, brands, prices and discounts, colours, images and selling-fast flags.

- API page: [https://dataguru.cc/apis/asos-product-search/](https://dataguru.cc/apis/asos-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/asos/products/search`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Example: [examples/e-commerce/asos-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/asos-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "asos-product-search",
            query="wide leg jeans",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 200). Default: `48`. |
| `location` | string | no | Two-letter country code of the ASOS store to search (default US). Supported: US, GB, AU, FR, DE, AT, IT, ES, NL, SE, DK, PL, PR. Prices are in that store's currency. |
| `query` | string | yes | Search keywords, e.g. "wide leg jeans" |

## AliExpress Product Search API

Search AliExpress by keyword and get matching products with titles, prices, discounts, ratings, units sold, images, and shipping details.

- API page: [https://dataguru.cc/apis/aliexpress-product-search/](https://dataguru.cc/apis/aliexpress-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/aliexpress/products/search`
- Price: $0.0009 per successful request ($0.90 per 1,000)
- Example: [examples/e-commerce/aliexpress-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/aliexpress-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "aliexpress-product-search",
            query="bluetooth headphones",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 60). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). Prices, currency and title language follow this country. |
| `query` | string | yes | Search keywords, e.g. "bluetooth headphones" |

## Alibaba Product Details API

Get product details from an Alibaba product URL, including quantity-based prices, minimum order, specifications, purchase options, images and supplier information.

- API page: [https://dataguru.cc/apis/alibaba-product-details/](https://dataguru.cc/apis/alibaba-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/alibaba/products/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/e-commerce/alibaba-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/alibaba-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "alibaba-product-details",
            product_url="https://www.alibaba.com/product-detail/Us-Warehouse-Direct-Sales-Noise-Cancelling_1602004873313.html",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). Prices and currency follow this country. |
| `product_url` | string | yes | Full Alibaba product URL (e.g. https://www.alibaba.com/product-detail/Wireless-Headphones_1601749124707.html). |

## Alibaba Product Search API

Search Alibaba by keyword and get matching wholesale products with titles, price ranges, minimum order quantities, images, and supplier details.

- API page: [https://dataguru.cc/apis/alibaba-product-search/](https://dataguru.cc/apis/alibaba-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/alibaba/products/search`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/e-commerce/alibaba-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/alibaba-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "alibaba-product-search",
            query="wireless headphones",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 40). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). Prices and currency follow this country. |
| `query` | string | yes | Search keywords in English, e.g. "wireless headphones" |

## Amazon Appstore API

Scrape an Amazon Appstore (MAS) app listing for title, price, developer info, permissions, screenshots and technical details.

- API page: [https://dataguru.cc/apis/amazon-appstore/](https://dataguru.cc/apis/amazon-appstore/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/appstore`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/amazon-appstore](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-appstore)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "amazon-appstore",
            product_url="https://www.amazon.com/Netflix-Inc/dp/B005ZXWMUS",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |
| `product_url` | string | yes | Provide the full Amazon Appstore app URL to scrape (MAS listing). |

## Amazon Best Sellers API

Get the current Amazon Best Sellers ranking for a category, with rank, title, price and rating.

- API page: [https://dataguru.cc/apis/amazon-bestsellers/](https://dataguru.cc/apis/amazon-bestsellers/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/bestsellers`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/amazon-bestsellers](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-bestsellers)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "amazon-bestsellers",
            category="electronics",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | yes | Amazon Best Sellers category slug as it appears in the URL, e.g. electronics, books, toys-and-games. |
| `limit` | integer | no | Maximum number of ranked products to return (1-50). Default: `10`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |

## Amazon Category Directory API

Get the Amazon department directory with names, slugs, Best Sellers URLs, and browse node ids where Amazon links them.

- API page: [https://dataguru.cc/apis/amazon-category-directory/](https://dataguru.cc/apis/amazon-category-directory/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/categories`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/amazon-category-directory](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-category-directory)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("amazon-category-directory")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

This API takes no parameters.

## Amazon Category Listings API

List the products Amazon features on a category page from a browse node id or category URL, with ASINs, titles, prices, ratings, images and product URLs.

- API page: [https://dataguru.cc/apis/amazon-category-listings/](https://dataguru.cc/apis/amazon-category-listings/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/categories/listings`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/amazon-category-listings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-category-listings)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "amazon-category-listings",
            category="172282",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | yes | Browse node id (e.g. 172282) or amazon.com category URL such as https://www.amazon.com/gp/browse.html?node=172282. |
| `limit` | integer | no | Maximum number of products to return (1-50). Default: `10`. |

## Amazon Keyword Search API

Search Amazon by keyword and get matching products with titles, prices, ratings and review counts.

- API page: [https://dataguru.cc/apis/amazon-keyword-search/](https://dataguru.cc/apis/amazon-keyword-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/keyword-search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/amazon-keyword-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-keyword-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "amazon-keyword-search",
            query="wireless mouse",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of products to return (1-50). Default: `10`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |
| `query` | string | yes | Search keywords, e.g. "wireless mouse". |

## Amazon Product Details API

Get product details from an Amazon product URL, including price, availability, ratings, reviews, images and seller.

- API page: [https://dataguru.cc/apis/amazon-products-search/](https://dataguru.cc/apis/amazon-products-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/products/search`
- Price: $0.003 per successful request ($3.00 per 1,000)
- Example: [examples/e-commerce/amazon-products-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-products-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "amazon-products-search",
            product_url="https://www.amazon.com/Logitech-Wireless-Mouse-M185-Swift/dp/B004YAVF8I/ref=sr_1_1?dib=eyJ2IjoiMSJ9.0P4JRjoVwDFJUHZ3_u9cSo_V4-jIdvCoPNXHypowr5O9-zUqgykAycFSZ1yfRT88jlFn4I084fPzsvDCu0IIMVLziVY368NBA1lGyKAG7hK4bl34clMOuh4MSmZh1OF8Ip0pwslRtJrG7vwSpfCydTgUSDAKCUl_lgsrS1EhXRI_FeyTegbQVdeGq-hnR60SSn3TKwn1mEz5ibY2uAXFrJPTxlq-9O_KJYeij8xc7Rk.JoAR_4SslfT9bcafqePe5JVvppGjTf-wNvteZBPWUDQ&dib_tag=se&keywords=wireless+mouse&qid=1795005554&sr=8-1",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Provide the full Amazon Product URL to scrape |

## Amazon Seller Listings API

Get products sold by an Amazon seller from a seller id or seller storefront URL, with ASINs, titles, prices, ratings, images, and product URLs.

- API page: [https://dataguru.cc/apis/amazon-shop-listings/](https://dataguru.cc/apis/amazon-shop-listings/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/shops/listings`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/amazon-shop-listings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-shop-listings)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "amazon-shop-listings",
            shop="ATVPDKIKX0DER",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of products to return (1-48). Default: `10`. |
| `shop` | string | yes | Amazon seller id or storefront URL such as https://www.amazon.com/s?me=ATVPDKIKX0DER. |

## Amazon Today's Deals API

Get current Amazon Today's Deals, including deal price, list price, discount, badge, ASINs, titles, images and product URLs.

- API page: [https://dataguru.cc/apis/amazon-todays-deals/](https://dataguru.cc/apis/amazon-todays-deals/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/deals`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/amazon-todays-deals](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/amazon-todays-deals)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "amazon-todays-deals",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of deals to return (1-50). Default: `10`. |

## Best Buy Product Details API

Get product details from a BestBuy.com product URL, including price, ratings, specifications, images and availability.

- API page: [https://dataguru.cc/apis/bestbuy-product-details/](https://dataguru.cc/apis/bestbuy-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/bestbuy/products/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/e-commerce/bestbuy-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/bestbuy-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "bestbuy-product-details",
            product_url="https://www.bestbuy.com/product/apple-airpods-4-white/JJGCQ83JQ5",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Best Buy product URL (e.g. https://www.bestbuy.com/site/hp-14-laptop.../6667483.p?skuId=6667483). |

## Costco Product Details API

Get product details from a Costco.com product URL, including price, ratings, features, specifications and images.

- API page: [https://dataguru.cc/apis/costco-product-details/](https://dataguru.cc/apis/costco-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/costco/products/details`
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Example: [examples/e-commerce/costco-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/costco-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "costco-product-details",
            product_url="https://www.costco.com/p/-/costco-shop-card/10024438",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Costco product URL (e.g. https://www.costco.com/p/-/costco-shop-card/10024438). |

## DirectMacro Product Details API

Scrape DirectMacro product details from a product URL or manufacturer part number, including price, condition, stock, specifications, images, and identifiers.

- API page: [https://dataguru.cc/apis/directmacro-product-details/](https://dataguru.cc/apis/directmacro-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/directmacro/products/details`
- Price: $0.0011 per successful request ($1.10 per 1,000)
- Example: [examples/e-commerce/directmacro-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/directmacro-product-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full DirectMacro product URL or manufacturer part number. |

## DirectMacro Search API

Search DirectMacro by keyword, part number, search URL, or category URL and get matching IT hardware listings with SKU, price, and product URL.

- API page: [https://dataguru.cc/apis/directmacro-search/](https://dataguru.cc/apis/directmacro-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/directmacro/search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/directmacro-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/directmacro-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "directmacro-search",
            query="ssd",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of listings to return (1-45). Default: `10`. |
| `page` | integer | no | Page number of search results. A page holds 5, 10, 15, 20, 25 or 45 products, the smallest size that fits `limit`; use one of these as `limit` when paging. Default: `1`. |
| `query` | string | yes | Search keyword, manufacturer part number, or a DirectMacro search/category URL. |

## Etsy Product Details API

Get listing details from an Etsy product URL, including price and discount, stock, variations, ratings and reviews, shipping, materials, images, description and shop information.

- API page: [https://dataguru.cc/apis/etsy-product-details/](https://dataguru.cc/apis/etsy-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/etsy/products/details`
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Example: [examples/e-commerce/etsy-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/etsy-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "etsy-product-details",
            product_url="https://www.etsy.com/listing/1301860928/personalized-leather-duffle-bag-handmade",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). Prices and shipping are shown for that country. |
| `product_url` | string | yes | Full Etsy listing URL (e.g. https://www.etsy.com/listing/1016735270/leather-duffel-weekender-bag-men). |

## Etsy Product Search API

Search Etsy by keyword and get matching listings with titles, prices and discounts, shop names and ratings, badges, free-shipping flags and images.

- API page: [https://dataguru.cc/apis/etsy-product-search/](https://dataguru.cc/apis/etsy-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/etsy/products/search`
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Example: [examples/e-commerce/etsy-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/etsy-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "etsy-product-search",
            query="leather duffle bag",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 12, the first page of results). Default: `12`. |
| `location` | string | no | Two-letter country code (default US). Prices are shown in that country's currency. |
| `query` | string | yes | Search keywords, e.g. "leather duffle bag" |

## Flipkart Product Details API

Get product details from a Flipkart product URL, including price and MRP, ratings with breakdown, specifications, images, seller, delivery and featured reviews.

- API page: [https://dataguru.cc/apis/flipkart-product-details/](https://dataguru.cc/apis/flipkart-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/flipkart/products/details`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/flipkart-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/flipkart-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "flipkart-product-details",
            product_url="https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full Flipkart product URL (e.g. https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK). |

## Flipkart Product Search API

Search Flipkart (India) by keyword and get matching products with titles, prices in INR, discounts, ratings, key specifications, images and badges.

- API page: [https://dataguru.cc/apis/flipkart-product-search/](https://dataguru.cc/apis/flipkart-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/flipkart/products/search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/flipkart-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/flipkart-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "flipkart-product-search",
            query="iphone",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 40). Default: `24`. |
| `query` | string | yes | Search keywords, e.g. "iphone" |

## Home Depot Product Details API

Get maximum detailed product data from a HomeDepot.com product URL using deep Apollo state and schema parsing.

- API page: [https://dataguru.cc/apis/homedepot-product-details/](https://dataguru.cc/apis/homedepot-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/homedepot/products/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/e-commerce/homedepot-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/homedepot-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "homedepot-product-details",
            product_url="https://www.homedepot.com/p/DEWALT-20V-MAX-Cordless-1-2-in-Drill-Driver-2-20V-1-3Ah-Batteries-Charger-and-Bag-DCD771C2/204279858",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Home Depot product URL (e.g. https://www.homedepot.com/p/.../322138483). |

## Home Depot Product Search API

Search HomeDepot.com by keyword and get matching products with prices, ratings, review counts, images, inventory, and badges.

- API page: [https://dataguru.cc/apis/homedepot-product-search/](https://dataguru.cc/apis/homedepot-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/homedepot/products/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/e-commerce/homedepot-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/homedepot-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "homedepot-product-search",
            query="dewalt drill",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return. Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "dewalt drill" |

## Lazada Product Details API

Get product details from a Lazada product URL, including price, discount, ratings, purchase options, specifications, images, seller and delivery information.

- API page: [https://dataguru.cc/apis/lazada-product-details/](https://dataguru.cc/apis/lazada-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/lazada/products/details`
- Price: $0.0059 per successful request ($5.90 per 1,000)
- Example: [examples/e-commerce/lazada-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/lazada-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "lazada-product-details",
            product_url="https://www.lazada.sg/products/pdp-i3302822313.html",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full Lazada product URL from any Lazada country site (e.g. https://www.lazada.sg/products/pdp-i3325102351.html). |

## Lazada Product Search API

Search Lazada in Singapore, Malaysia, the Philippines, Thailand, Vietnam or Indonesia by keyword and get matching products with titles, prices, discounts, ratings, units sold, images and sellers.

- API page: [https://dataguru.cc/apis/lazada-product-search/](https://dataguru.cc/apis/lazada-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/lazada/products/search`
- Price: $0.012 per successful request ($12.00 per 1,000)
- Example: [examples/e-commerce/lazada-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/lazada-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "lazada-product-search",
            query="xiaomi band",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 40). Default: `24`. |
| `location` | string | no | Two-letter code of the Lazada country site to search (SG, MY, PH, TH, VN or ID; default SG). Prices are in that country's currency. |
| `query` | string | yes | Search keywords, e.g. "xiaomi band" |

## Mercado Libre Product Details API

Get product details from a Mercado Libre product URL, including price and discount, installments, ratings, seller reputation, stock, specifications, variations, images and description.

- API page: [https://dataguru.cc/apis/mercadolibre-product-details/](https://dataguru.cc/apis/mercadolibre-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/mercadolibre/products/details`
- Price: $0.0062 per successful request ($6.20 per 1,000)
- Example: [examples/e-commerce/mercadolibre-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/mercadolibre-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "mercadolibre-product-details",
            product_url="https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full Mercado Libre product URL from any supported country site (e.g. https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835). |

## Mercado Libre Product Search API

Search Mercado Libre by keyword in a Latin American country and get matching listings with titles, prices in local currency, discounts, installments, ratings, sellers, shipping and images.

- API page: [https://dataguru.cc/apis/mercadolibre-product-search/](https://dataguru.cc/apis/mercadolibre-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/mercadolibre/products/search`
- Price: $0.0063 per successful request ($6.30 per 1,000)
- Example: [examples/e-commerce/mercadolibre-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/mercadolibre-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "mercadolibre-product-search",
            query="iphone",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (1-50). Default: `24`. |
| `location` | string | no | Two-letter code of the Mercado Libre country site to search (default AR). One of AR, MX, BR, CO, CL, PE, UY, EC. |
| `query` | string | yes | Search keywords, e.g. "iphone" |

## SHEIN Product Details API

Get SHEIN product details including price, brand, images, variants, specifications, ratings, and breadcrumbs from a product URL or goods id.

- API page: [https://dataguru.cc/apis/shein-product-details/](https://dataguru.cc/apis/shein-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/shein/products/details`
- Price: $0.0047 per successful request ($4.70 per 1,000)
- Example: [examples/e-commerce/shein-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/shein-product-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code used for geolocation (default US). |
| `product_url` | string | yes | Full SHEIN product URL or numeric goods id (e.g. https://us.shein.com/Avenya-Halter-Neck-Tie-Back-Sexy-Ruffle-Mini-Dress-Party-Dress-Wedding-Guest-Outfit-Night-Out-Event-Birthday-Party-p-559080414.html). |

## SHEIN Product Search API

Search SHEIN products by keyword and get titles, prices, ratings, categories, images, and product URLs.

- API page: [https://dataguru.cc/apis/shein-product-search/](https://dataguru.cc/apis/shein-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/shein/products/search`
- Price: $0.0015 per successful request ($1.50 per 1,000)
- Example: [examples/e-commerce/shein-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/shein-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "shein-product-search",
            query="dress",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Number of products to return (up to 20). Default: `20`. |
| `location` | string | no | Two-letter country code used for geolocation (default US). |
| `query` | string | yes | Search keywords, e.g. "dress" or "sneakers" |

## Shopee Product Details API

Get detailed product data from a Shopee product URL, including title, description, all images, variations with stock status, attributes, specifications, ratings and seller location. Prices are not included because Shopee shows them only to logged-in shoppers, so the price fields are usually null.

- API page: [https://dataguru.cc/apis/shopee-product-details/](https://dataguru.cc/apis/shopee-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/shopee/products/details`
- Price: $0.0021 per successful request ($2.10 per 1,000)
- Example: [examples/e-commerce/shopee-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/shopee-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "shopee-product-details",
            product_url="https://shopee.sg/🔥ready-stock🔥-Wireless-Mouse-2.4Ghz-Receiver-Optical-Adjustable-Silent-led-usb-Rechargeable-for-Laptop-notebook-鼠标-i.520130789.12815045869",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full Shopee product URL (e.g. https://shopee.sg/product-name-i.12345678.9876543210). |
| `region` | string | no | Two-letter country/region code (default SG). |

## Shopee Product Search API

Search Shopee products by keyword across Southeast Asia and global regional markets (Singapore, Malaysia, Philippines, etc.) and get items with titles, prices, ratings, discount rates, seller locations, and high-resolution images.

- API page: [https://dataguru.cc/apis/shopee-product-search/](https://dataguru.cc/apis/shopee-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/shopee/products/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/e-commerce/shopee-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/shopee-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "shopee-product-search",
            query="wireless earbuds",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return. Default: `20`. |
| `page` | integer | no | Page number for pagination. Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "wireless earbuds" or "mechanical keyboard" |
| `region` | string | no | Two-letter country/region code (SG, MY, PH, ID, VN, TH, TW, BR). Default: `SG`. |

## Taobao Category Directory API

Get the public Taobao category directory from the overseas homepage, with category ids, names, and catalogue URLs.

- API page: [https://dataguru.cc/apis/taobao-category-directory/](https://dataguru.cc/apis/taobao-category-directory/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/taobao/categories`
- Price: $0.0005 per successful request ($0.50 per 1,000)
- Example: [examples/e-commerce/taobao-category-directory](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/taobao-category-directory)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "taobao-category-directory",
            location="SG",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Country homepage to read the directory from. Default: `SG`. |

## Taobao Category Listings API

List Taobao and Tmall products in a catalogue category from a category id or category URL, with titles, prices, ratings, shop names, and item URLs.

- API page: [https://dataguru.cc/apis/taobao-category-listings/](https://dataguru.cc/apis/taobao-category-listings/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/taobao/categories/listings`
- Price: $0.0005 per successful request ($0.50 per 1,000)
- Example: [examples/e-commerce/taobao-category-listings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/taobao-category-listings)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "taobao-category-listings",
            category="50043364",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | yes | Numeric category id or catalogue category URL such as https://www.taobao.com/list/category/50043364.htm. |
| `limit` | integer | no | Number of products to return (1-20). Default: `20`. |

## Taobao Product Details API

Get Taobao or Tmall product details from a catalogue item URL or item key, including price, main image, shop scores, location, breadcrumbs, and a sample review. The site often shortens the title here; the search and listing endpoints return it in full.

- API page: [https://dataguru.cc/apis/taobao-product-details/](https://dataguru.cc/apis/taobao-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/taobao/products/details`
- Price: $0.0005 per successful request ($0.50 per 1,000)
- Example: [examples/e-commerce/taobao-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/taobao-product-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Catalogue item URL or item key from the search or listing endpoints (e.g. https://www.taobao.com/list/item/azNURlI0Q1BlYlJxNFNxQW9RS1ZZQT09.htm). Numeric item ids are not supported. |

## Taobao Product Search API

Search Taobao and Tmall by keyword or catalogue search URL and get the first 20 products with full titles, prices, ratings, shop names, images, and catalogue URLs. Chinese keywords give the best coverage; a keyword without a page in the public catalogue returns an empty list.

- API page: [https://dataguru.cc/apis/taobao-product-search/](https://dataguru.cc/apis/taobao-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/taobao/products/search`
- Price: $0.0007 per successful request ($0.70 per 1,000)
- Example: [examples/e-commerce/taobao-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/taobao-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "taobao-product-search",
            query="蓝牙耳机",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Number of products to return (1-20). Default: `20`. |
| `location` | string | no | Country catalogue to search. It sets the currency of the local price. Default: `SG`. |
| `query` | string | yes | Search keywords, or a Taobao catalogue search URL such as https://sg.world.taobao.com/product/esp32.htm. |

## Taobao Shop Listings API

Get a Taobao or Tmall shop profile and its catalogue products from a shop id or shop URL, including shop scores, titles, prices, and item URLs.

- API page: [https://dataguru.cc/apis/taobao-shop-listings/](https://dataguru.cc/apis/taobao-shop-listings/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/taobao/shops/listings`
- Price: $0.0005 per successful request ($0.50 per 1,000)
- Example: [examples/e-commerce/taobao-shop-listings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/taobao-shop-listings)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "taobao-shop-listings",
            shop="235362957",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Number of products to return (1-60). Default: `20`. |
| `shop` | string | yes | Numeric shop id or catalogue shop URL such as https://www.taobao.com/list/dianpu/235362957.htm. |

## Target Product Details API

Get product details from a Target.com product URL, including price, ratings, specifications, images and availability.

- API page: [https://dataguru.cc/apis/target-product-details/](https://dataguru.cc/apis/target-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/target/products/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/e-commerce/target-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/target-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "target-product-details",
            product_url="https://www.target.com/p/apple-airpods-5-wireless-earbuds-with-active-noise-cancellation-and-wireless-charging-case/-/A-85978619",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Target product URL (e.g. https://www.target.com/p/.../-/A-93606140). |

## Target Product Search API

Search Target.com by keyword and get matching products with titles, prices, ratings, review counts, images, and specifications.

- API page: [https://dataguru.cc/apis/target-product-search/](https://dataguru.cc/apis/target-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/target/products/search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/e-commerce/target-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/target-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "target-product-search",
            query="airpods",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return. Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "airpods" |

## TikTok Shop API

Scrape TikTok Shop product details, sale price, sales count, creator commission rate and seller profile.

- API page: [https://dataguru.cc/apis/tiktok-shop/](https://dataguru.cc/apis/tiktok-shop/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/shop`
- Price: $0.0035 per successful request ($3.50 per 1,000)
- Example: [examples/e-commerce/tiktok-shop](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/tiktok-shop)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        # Replace the example value with a real one before running.
        data = dg.call(
            "tiktok-shop",
            product_url="https://shop.tiktok.com/view/product/<product-id>",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | TikTok Shop product URL or ID (e.g. https://shop.tiktok.com/view/product/1732456455872549375) |

## Walmart Product Details API

Scrape Walmart product details, pricing, stock, local store pickup, aisle location, and seller info.

- API page: [https://dataguru.cc/apis/walmart-products-details/](https://dataguru.cc/apis/walmart-products-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/walmart/products/details`
- Price: $0.0019 per successful request ($1.90 per 1,000)
- Example: [examples/e-commerce/walmart-products-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/walmart-products-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "walmart-products-details",
            product_url="https://www.walmart.com/ip/New-Gourmia-1700W-6-Slice-Digital-Toaster-Oven-Air-Fryer-With-19-One-Touch-Presets-Stainless-Steel/1438286796?classType=VARIANT&athbdg=L1102",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US). Default: `US`. |
| `product_url` | string | yes | Provide the full Walmart Product URL to scrape. |
| `zip_code` | string | no | US ZIP code to check local pickup availability and aisle location (e.g. 75001). |

## Walmart Search API

Search Walmart by keyword or search URL and get matching products, seller details, ratings and reviews.

- API page: [https://dataguru.cc/apis/walmart-search/](https://dataguru.cc/apis/walmart-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/walmart/search`
- Price: $0.0036 per successful request ($3.60 per 1,000)
- Example: [examples/e-commerce/walmart-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/walmart-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "walmart-search",
            query="https://www.walmart.com/search?q=air+fryer",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US). Default: `US`. |
| `page` | integer | no | Page number of search results. Default: `1`. |
| `query` | string | yes | Search keyword or full Walmart search URL (e.g. "air fryer" or "https://www.walmart.com/search?q=air+fryer"). |

## Wayfair Product Details API

Get product details from a Wayfair.com product URL, including price, ratings, specifications, dimensions, images and availability.

- API page: [https://dataguru.cc/apis/wayfair-product-details/](https://dataguru.cc/apis/wayfair-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/wayfair/products/details`
- Price: $0.0032 per successful request ($3.20 per 1,000)
- Example: [examples/e-commerce/wayfair-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/wayfair-product-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "wayfair-product-details",
            product_url="https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-upholstered-sofa-w110562316.html",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Wayfair product URL (e.g. https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-upholstered-sofa-w110562316.html). |

## Wayfair Product Search API

Search Wayfair.com by keyword and get matching products with titles, brands, prices, ratings, review counts, images, and delivery details.

- API page: [https://dataguru.cc/apis/wayfair-product-search/](https://dataguru.cc/apis/wayfair-product-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/wayfair/products/search`
- Price: $0.0032 per successful request ($3.20 per 1,000)
- Example: [examples/e-commerce/wayfair-product-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/wayfair-product-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "wayfair-product-search",
            query="blue velvet armchair",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 48). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "blue velvet armchair" |

## eBay Product Details API

Scrape eBay product details, price, condition, seller feedback, specifications, shipping, and return policies.

- API page: [https://dataguru.cc/apis/ebay-product-details/](https://dataguru.cc/apis/ebay-product-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/ebay/products/details`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/e-commerce/ebay-product-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/ebay-product-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US, SG). UK is accepted and mapped to GB. Default: `US`. |
| `product_url` | string | yes | Full eBay Product URL or Item ID (e.g. 168130314813 or https://www.ebay.com/itm/168130314813). |

## eBay Search API

Scrape eBay search results including listings, prices, conditions, filters, categories, related searches, and pagination. Accepts a keyword or an eBay search or category browse URL.

- API page: [https://dataguru.cc/apis/ebay-search/](https://dataguru.cc/apis/ebay-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/ebay/search`
- Price: $0.0026 per successful request ($2.60 per 1,000)
- Example: [examples/e-commerce/ebay-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/e-commerce/ebay-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "ebay-search",
            query="macbook pro",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of listings to return (1-60). One eBay results page holds up to 60. Default: `60`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, SG). UK is accepted and mapped to GB. Default: `US`. |
| `query` | string | yes | Search query or full eBay search/browse URL (e.g. 'macbook pro' or 'https://www.ebay.com/b/...'). |
