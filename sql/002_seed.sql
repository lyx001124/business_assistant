USE business_assistant;

INSERT IGNORE INTO categories (id, name, description) VALUES
(1, 'Electronics', '电子数码'), (2, 'Furniture', '办公家具'), (3, 'Accessories', '配件周边');

INSERT IGNORE INTO suppliers (id, name, contact_name, phone, city) VALUES
(1, '华东数码供应', '王经理', '021-88880001', '上海'),
(2, '京联办公', '李主管', '010-66660002', '北京'),
(3, '深创配件', '陈小姐', '0755-77770003', '深圳');

INSERT IGNORE INTO products (id, sku, name, category_id, unit_price, stock_qty, status) VALUES
(1, 'E-LAP-001', 'Laptop', 1, 5999, 42, 'active'),
(2, 'E-MOU-002', 'Mouse', 1, 99, 200, 'active'),
(3, 'E-KEY-003', 'Keyboard', 1, 299, 85, 'active'),
(4, 'F-CHA-004', 'Chair', 2, 899, 30, 'active'),
(5, 'F-DSK-005', 'Desk', 2, 1599, 18, 'active'),
(6, 'E-MON-006', 'Monitor', 1, 1999, 55, 'active'),
(7, 'E-HDP-007', 'Headphones', 1, 599, 120, 'active'),
(8, 'E-CAM-008', 'Webcam', 1, 299, 90, 'active'),
(9, 'A-USB-009', 'USB Hub', 3, 129, 150, 'active'),
(10, 'A-PAD-010', 'Mouse Pad', 3, 49, 300, 'discontinued');

INSERT IGNORE INTO product_suppliers VALUES
(1,1,5200,1),(2,1,65,1),(3,1,210,1),(4,2,720,1),(5,2,1280,1),(6,1,1750,1),(7,3,420,1),(8,3,210,1),(9,3,85,1);

INSERT IGNORE INTO customers (id, name, email, city, tier, join_date) VALUES
(1,'Zhang San','zhang@example.com','Shanghai','gold','2024-01-15'),
(2,'Li Si','li@example.com','Beijing','standard','2024-02-20'),
(3,'Wang Wu','wang@example.com','Shanghai','silver','2024-03-10'),
(4,'Zhao Liu','liu@example.com','Guangzhou','standard','2024-04-05'),
(5,'Chen Qi','chen@example.com','Shenzhen','gold','2024-05-12'),
(6,'Sun Ba','sun@example.com','Hangzhou','standard','2024-06-01');

INSERT IGNORE INTO orders (id, customer_id, order_date, status, shipping_city, note) VALUES
(1,1,'2025-01-15','completed','Shanghai',NULL),(2,1,'2025-01-16','completed','Shanghai','加急'),
(3,2,'2025-02-10','completed','Beijing',NULL),(4,2,'2025-02-15','completed','Beijing',NULL),
(5,3,'2025-03-05','completed','Shanghai',NULL),(6,3,'2025-03-20','cancelled','Shanghai','客户取消'),
(7,4,'2025-03-25','completed','Guangzhou',NULL),(8,4,'2025-04-01','completed','Guangzhou',NULL),
(9,5,'2025-04-10','completed','Shenzhen',NULL),(10,5,'2025-04-15','shipped','Shenzhen',NULL),
(11,1,'2025-04-20','completed','Shanghai',NULL),(12,2,'2025-05-01','pending','Beijing','等待付款'),
(13,6,'2025-05-08','completed','Hangzhou','新品');

INSERT IGNORE INTO order_items (id, order_id, product_id, quantity, unit_price, line_amount) VALUES
(1,1,1,1,5999,5999),(2,2,2,2,99,198),(3,3,3,1,299,299),(4,4,5,1,1599,1599),
(5,5,6,2,1999,3998),(6,6,7,1,599,599),(7,7,1,1,5999,5999),(8,8,4,2,899,1798),
(9,9,8,3,299,897),(10,10,2,5,99,495),(11,11,3,1,299,299),(12,12,6,1,1999,1999),
(13,13,9,2,129,258),(14,13,2,1,99,99),(15,5,7,1,599,599);

INSERT IGNORE INTO payments (id, order_id, pay_method, amount, paid_at, status) VALUES
(1,1,'alipay',5999,'2025-01-15 10:00:00','paid'),(2,2,'wechat',198,'2025-01-16 14:20:00','paid'),
(3,3,'card',299,'2025-02-10 09:15:00','paid'),(4,4,'alipay',1599,'2025-02-15 16:40:00','paid'),
(5,5,'card',3998,'2025-03-05 11:00:00','paid'),(6,6,'wechat',599,'2025-03-20 08:30:00','refunded'),
(7,7,'alipay',5999,'2025-03-25 19:00:00','paid'),(8,8,'card',1798,'2025-04-01 12:10:00','paid'),
(9,9,'wechat',897,'2025-04-10 20:00:00','paid'),(10,11,'alipay',299,'2025-04-20 15:30:00','paid'),
(11,13,'alipay',357,'2025-05-08 10:05:00','paid');

INSERT IGNORE INTO inventory_movements (id, product_id, delta_qty, reason, ref_order_id, created_at) VALUES
(1,1,-1,'sale',1,'2025-01-15 10:00:00'),(2,2,-2,'sale',2,'2025-01-16 14:20:00'),
(3,1,50,'purchase',NULL,'2025-01-01 09:00:00'),(4,6,-2,'sale',5,'2025-03-05 11:00:00'),
(5,7,30,'purchase',NULL,'2025-02-01 09:00:00'),(6,9,-2,'sale',13,'2025-05-08 10:05:00'),
(7,10,-5,'adjustment',NULL,'2025-04-01 00:00:00');

