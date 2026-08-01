# 订单 API

permission: business.read

## 查询订单列表

`GET /api/v1/business/orders`

参数：

- `customer_id`：可选，按客户过滤。
- `status`：可选，可取 pending、shipped、completed、cancelled。
- `start_date`、`end_date`：可选，按订单日期过滤。
- `page`：默认 1。
- `page_size`：默认 20，最大 100。

响应包含订单 ID、客户、订单日期、状态、配送城市和订单金额。

## 查询订单详情

`GET /api/v1/business/orders/{order_id}`

返回订单头、商品明细和支付记录，不返回客户密码等敏感信息。

