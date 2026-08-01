# 电商业务数据结构

订单金额由 `order_items.line_amount` 汇总，`orders` 不包含总金额字段。

- customers 1:N orders
- orders 1:N order_items
- products 1:N order_items
- orders 1:N payments
- products N:M suppliers，通过 product_suppliers 关联
- products 1:N inventory_movements

