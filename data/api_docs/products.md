# 商品与库存 API

permission: business.read

`GET /api/v1/business/products`

支持 `category_id`、`status`、`stock_below` 和 `keyword` 参数。返回 SKU、名称、价格、库存和状态。

`GET /api/v1/business/inventory/movements`

支持按 `product_id`、`reason`、开始时间和结束时间过滤库存流水。

