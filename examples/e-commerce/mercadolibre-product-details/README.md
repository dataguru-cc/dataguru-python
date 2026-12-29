# Mercado Libre Product Details API: Python example

Get product details from a Mercado Libre product URL, including price and discount, installments, ratings, seller reputation, stock, specifications, variations, images and description.

A working Python example for the DataGuru **Mercado Libre Product Details API**, a Mercado Libre scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/mercadolibre-product-details/
- Documentation: https://dataguru.cc/documentation/mercadolibre-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/mercadolibre/products/details`
- Price: $0.0062 per successful request ($6.20 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | Full Mercado Libre product URL from any supported country site (e.g. https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835). |

## Response

Top-level fields: `item_id`, `catalog_product_id`, `title`, `condition_and_sales`, `url`, `country`, `site`, `price`, `rating`, `review_count`, `brand`, `sku`, `gtin`, `in_stock`, `available_quantity`, `free_shipping`, `fulfillment`, `seller`, `images`, `description`, `specifications`, `variations`, `breadcrumbs`, `category_id`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "item_id": "MLA2396564888",
  "catalog_product_id": "MLA1055308835",
  "title": "Apple iPhone 17 (256 GB) - Lavanda - Distribuidor Autorizado",
  "condition_and_sales": "Nuevo | +1000 vendidos",
  "url": "https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835",
  "country": "AR",
  "site": "mercadolibre.com.ar",
  "price": {
    "current_price": 2699999,
    "original_price": 2949999,
    "discount_percent": 8,
    "currency": "ARS",
    "installments": "Mismo precio en 12 cuotas de ARS 224,999.92"
  },
  "rating": 4.9,
  "review_count": 24791,
  "brand": "Apple",
  "sku": "MLA1055308835",
  "gtin": null,
  "in_stock": true,
  "available_quantity": "+50 disponibles",
  "free_shipping": true,
  "fulfillment": "fulfillment",
  "seller": {
    "name": "Apple",
    "id": "2386762620",
    "official_store": true,
    "reputation_level": "5_green",
    "power_seller_status": "platinum"
  },
  "images": [
    "https://http2.mlstatic.com/D_NQ_NP_951124-MLA92147446613_092025-O.webp",
    "https://http2.mlstatic.com/D_NQ_NP_804510-MLA91746481898_092025-O.webp",
    "https://http2.mlstatic.com/D_NQ_NP_686318-MLA92147271815_092025-O.webp",
    "https://http2.mlstatic.com/D_NQ_NP_806319-MLA91746472318_092025-O.webp",
    "https://http2.mlstatic.com/D_NQ_NP_893721-MLA92147233015_092025-O.webp"
  ],
  "description": "iPhone 17. Aún más sorprendente. Aún más resistente. Pantalla ProMotion de 6.3 pulgadas¹, Ceramic Shield 2, cámaras traseras de 48 MP, cámara frontal Center Stage, chip A19 y más. • AÚN MÁS SORPRENDENTE. AÚN MÁS RESISTENTE. El iPhone 17 viene en cinco espectaculares colores, con una pantalla de 6.3 pulgadas más brillante¹ y frente de Ceramic Shield 2, que es 3 veces más resistente a los rayones²…",
  "specifications": {
    "Marca": "Apple",
    "Línea": "iPhone 17",
    "Modelo": "iPhone 17",
    "Color": "Lavanda",
    "Memoria interna": "256 GB",
    "Memoria RAM": "8 GB",
    "Con ranura para tarjeta de memoria": "No",
    "Red móvil": "5G",
    "Tipo de conector de carga": "USB-C",
    "Con conector USB": "Sí",
    "Con conector jack 3.5 mm": "No",
    "Con Wi-Fi": "Sí",
    "Con GPS": "Sí",
    "Con Bluetooth": "Sí",
    "Con NFC": "Sí",
    "Con mini-HDMI": "No",
    "Resolución de la cámara trasera principal": "48 Mpx",
    "Resolución de la cámara frontal principal": "18 Mpx",
    "Características principales de las cámaras": "Foto HDR, Autoenfoque",
    "Resolución de las cámaras traseras": "24 Mpx/48 Mpx",
    "Apertura del diafragma de la cámara trasera": "f 1.6",
    "Apertura del diafragma de la cámara frontal": "f 1.9",
    "Cantidad de cámaras traseras": "2",
    "Cantidad de cámaras frontales": "1",
    "Zoom digital": "10x",
    "Con cámara": "Sí",
    "Con flash en la cámara frontal": "Sí",
    "Clasificación IP": "IP68",
    "Con teclado QWERTY físico": "No",
    "Es resistente a salpicaduras": "Sí",
    "Es resistente al agua": "Sí",
    "Es resistente al polvo": "Sí",
    "Incluye lápiz": "No",
    "Es Dual SIM": "Sí",
    "Cantidad de ranuras para tarjeta SIM": "2",
    "Tamaños de tarjeta SIM compatibles": "Nano-SIM",
    "Con eSIM": "Sí",
    "Mes de lanzamiento": "Septiembre",
    "Año de lanzamiento": "2025",
    "Nombre del sistema operativo": "iOS",
    "Versión original del sistema operativo": "26",
    "Modelo del procesador": "A19",
    "Cantidad de núcleos del procesador": "6",
    "Tamaño de la pantalla": "6,3 \"",
    "Tipo de resolución de la pantalla": "HDR",
    "Resolución de la pantalla": "2634 px x 1206 px",
    "Tecnología de la pantalla": "OLED",
    "Tipo de pantalla": "Super Retina XDR",
    "Píxeles por pulgada de la pantalla": "460 ppi",
    "Frecuencia de actualización de la pantalla": "120 Hz",
    "Con pantalla táctil": "Sí",
    "Con pantalla plegable": "No",
    "Con pantalla secundaria táctil": "No",
    "Tipo de batería": "Ion de litio",
    "Con carga rápida": "Sí",
    "Con carga inalámbrica": "Sí",
    "Con batería removible": "No",
    "Con lector de huella digital": "No",
    "Con reconocimiento facial": "Sí",
    "Con botón SOS": "Sí",
    "Peso": "177 g",
    "Altura x Ancho x Profundidad": "14.96 cm x 7.15 cm x 7.95 mm",
    "Con acelerómetro": "Sí",
    "Con sensor de proximidad": "Sí",
    "Con giroscopio": "Sí",
    "Con brújula": "Sí",
    "Con barómetro": "Sí"
  },
  "variations": [
    {
      "name": "Color",
      "selected": "Lavanda",
      "options": [
        "Azul neblina",
        "Blanco",
        "Lavanda",
        "Negro",
        "Salvia"
      ]
    },
    {
      "name": "Memoria interna",
      "selected": "256 GB",
      "options": [
        "256 GB",
        "512 GB"
      ]
    }
  ],
  "breadcrumbs": [
    "Celulares y Teléfonos",
    "Celulares y Smartphones",
    "Apple Iphone"
  ],
  "category_id": "MLA1055",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Mercado Libre Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/mercadolibre/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
