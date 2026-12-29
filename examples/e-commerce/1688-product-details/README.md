# 1688 Product Details API: Python example

Get maximum detailed wholesale product data from a 1688.com offer URL including tiered wholesale price ladders, MOQ, full specifications, SKU variation matrix, supplier profile, and high-res media gallery.

A working Python example for the DataGuru **1688 Product Details API**, a 1688 scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/1688-product-details/
- Documentation: https://dataguru.cc/documentation/1688-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/1688/products/details`
- Price: $0.0007 per successful request ($0.70 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | no | Two-letter country code for proxy routing (default CN). |
| `product_url` | string | yes | Full 1688 offer URL (e.g. https://detail.1688.com/offer/896192389922.html). |

## Response

Top-level fields: `offer_id`, `title`, `url`, `category`, `pricing`, `trade_info`, `seller`, `specifications`, `specifications_detailed`, `sku_props`, `skus`, `images`, `video`, `services`, `package_info`, `detail_url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "offer_id": "841571573444",
  "title": "高级感ins条纹iphone16手机壳苹果17复古棕支架15pro max适用18软",
  "url": "https://detail.1688.com/offer/841571573444.html",
  "category": {
    "id": 1042207,
    "name": "手机保护套"
  },
  "pricing": {
    "display_price": "5.20-5.80",
    "min_price": 5.2,
    "max_price": 5.8,
    "currency": "CNY",
    "unit": "件",
    "price_ladder": [
      {
        "begin_amount": 1,
        "price": 5.8
      },
      {
        "begin_amount": 100,
        "price": 5.5
      },
      {
        "begin_amount": 1000,
        "price": 5.2
      }
    ]
  },
  "trade_info": {
    "min_order_quantity": 1,
    "total_inventory": 426830,
    "total_sold": 5892
  },
  "seller": {
    "company_name": "广东塔下科技有限责任公司",
    "login_id": "广州塔下数码科技",
    "user_id": 2887242526,
    "member_id": "b2b-288724252696949",
    "shop_url": "https://hztyjf.1688.com",
    "service_score": "4.0分",
    "repeat_purchase_rate": "76.88%"
  },
  "specifications": {
    "适用机型": "iPhone",
    "材质": "tpu",
    "工艺": "彩绘",
    "款式": "软壳",
    "品牌": "塔下",
    "功能": "防摔",
    "流行元素": "支架",
    "货号": "【糯米】117",
    "颜色": "烟灰蓝 竖条纹满屏+咖啡豆支架,豆粉色 粉棕竖条纹+酒啡豆支架,奶油黄 棕黑小点+烘咖圆支架,奶酪白 棕浪几何+檀棕圆支架,烟灰蓝 奶白签黑点+酸奶油圆支架",
    "适用型号": "18promax,18pro,18,17promax,17pro,17,16promax,16pro,16plus,16,15promax,15pro,15,14promax,14pro,14,13promax,13pro,13,12pro max(6.7),12/12pro,11",
    "支持订制": "支持",
    "风格": "日韩,艺术,个性,原创,几何,文艺,小众,ins风",
    "是否IP授权": "否",
    "颜色分类": "蓝色"
  },
  "specifications_detailed": [
    {
      "fid": 3216,
      "name": "颜色",
      "value": "烟灰蓝 竖条纹满屏+咖啡豆支架,豆粉色 粉棕竖条纹+酒啡豆支架,奶油黄 棕黑小点+烘咖圆支架,奶酪白 棕浪几何+檀棕圆支架,烟灰蓝 奶白签黑点+酸奶油圆支架",
      "values": [
        "烟灰蓝 竖条纹满屏+咖啡豆支架",
        "豆粉色 粉棕竖条纹+酒啡豆支架",
        "奶油黄 棕黑小点+烘咖圆支架",
        "奶酪白 棕浪几何+檀棕圆支架",
        "烟灰蓝 奶白签黑点+酸奶油圆支架"
      ]
    },
    {
      "fid": 100018377,
      "name": "适用型号",
      "value": "18promax,18pro,18,17promax,17pro,17,16promax,16pro,16plus,16,15promax,15pro,15,14promax,14pro,14,13promax,13pro,13,12pro max(6.7),12/12pro,11",
      "values": [
        "18promax",
        "18pro",
        "18",
        "17promax",
        "17pro"
      ]
    },
    {
      "fid": 401,
      "name": "风格",
      "value": "日韩,艺术,个性,原创,几何,文艺,小众,ins风",
      "values": [
        "日韩",
        "艺术",
        "个性",
        "原创",
        "几何"
      ]
    }
  ],
  "sku_props": [
    {
      "property_name": "颜色",
      "options": [
        {
          "name": "烟灰蓝 竖条纹满屏+咖啡豆支架",
          "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01tm6OXy1UWxSWTqPKQ_!!2887242526-0-cib.jpg"
        },
        {
          "name": "豆粉色 粉棕竖条纹+酒啡豆支架",
          "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN0184kkCT1UWxVkyPMVp_!!2887242526-0-cib.jpg"
        }
      ]
    },
    {
      "property_name": "适用型号",
      "options": [
        {
          "name": "18promax",
          "image_url": null
        },
        {
          "name": "18pro",
          "image_url": null
        }
      ]
    }
  ],
  "skus": [
    {
      "sku_id": "6300020934297",
      "spec_id": "ae809412564513e3afc39f3a7dbe30e6",
      "name": "奶酪白 棕浪几何+檀棕圆支架 > 18pro",
      "price": 5.8,
      "stock": 3995,
      "sale_count": 0
    },
    {
      "sku_id": "6079856422142",
      "spec_id": "5620929f2ef96602ed6942ff8b91adcb",
      "name": "烟灰蓝 奶白签黑点+酸奶油圆支架 > 15promax",
      "price": 5.8,
      "stock": 3971,
      "sale_count": 0
    },
    {
      "sku_id": "6079856422177",
      "spec_id": "54177fb0f188628e93bc843bf5b4426e",
      "name": "奶油黄 棕黑小点+烘咖圆支架 > 11",
      "price": 5.8,
      "stock": 3983,
      "sale_count": 0
    }
  ],
  "images": [
    "https://cbu01.alicdn.com/img/ibank/O1CN01tm6OXy1UWxSWTqPKQ_!!2887242526-0-cib.jpg",
    "https://cbu01.alicdn.com/img/ibank/O1CN010DXlUg1UWxSX6YcB3_!!2887242526-0-cib.jpg",
    "https://cbu01.alicdn.com/img/ibank/O1CN01JOcbtC1UWxSYS0PQl_!!2887242526-0-cib.jpg",
    "https://cbu01.alicdn.com/img/ibank/O1CN01TT6T9E1UWxSWTqTUc_!!2887242526-0-cib.jpg",
    "https://cbu01.alicdn.com/img/ibank/O1CN016Pudf51UWxSXV5kcW_!!2887242526-0-cib.jpg"
  ],
  "video": {
    "coverUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01FRNVr11Bs2zv18z4b_!!0-0-cib.jpg",
    "videoId": 485490473402,
    "state": 6,
    "title": "糯米 蓝条纹+棕支架",
    "videoUrl": "https://cloud.video.taobao.com/play/u/2887242526/p/2/e/6/t/1/485490473402.mp4"
  },
  "services": [
    {
      "name": "7天无理由退货",
      "description": "满足相应条件下，卖家需支持7天无理由，其中定制订单不支持“7天无理由退货”。",
      "link": null
    },
    {
      "name": "晚发必赔",
      "description": "若商家未按订单约定的时间发货，您可以在订单详情申请赔付",
      "link": "https://air.1688.com/app/ctf-page/protection-air/claim-rule.html"
    }
  ],
  "package_info": {
    "unit_weight": 0.04,
    "weights_per_sku": [
      {
        "volume": 0.0,
        "length": 0.0,
        "width": 0.0,
        "weight": 40,
        "height": 0.0
      }
    ]
  },
  "detail_url": "https://itemcdn.tmall.com/1688offer/icoss3128684688dc08aa6bcd06968d",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "1688 Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/1688/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://detail.1688.com/offer/940552377308.html"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
