import re


def generate_relationship_dot(message: str) -> str:
    requested = [
        name
        for name, words in {
            "customers": ("客户", "customer"),
            "orders": ("订单", "order"),
            "order_items": ("订单明细", "order item"),
            "products": ("商品", "product"),
            "payments": ("支付", "payment"),
            "suppliers": ("供应商", "supplier"),
        }.items()
        if any(word in message.lower() for word in words)
    ]
    nodes = requested or ["customers", "orders", "order_items", "products", "payments"]
    edges = [
        ("customers", "orders", "1:N"),
        ("orders", "order_items", "1:N"),
        ("products", "order_items", "1:N"),
        ("orders", "payments", "1:N"),
        ("suppliers", "products", "N:M"),
    ]
    edge_lines = [f'  "{left}" -> "{right}" [label="{label}"];' for left, right, label in edges if left in nodes and right in nodes]
    node_lines = [f'  "{re.sub(r"[^a-z_]", "", node)}" [shape=box];' for node in nodes]
    return "digraph BusinessSchema {\n  rankdir=LR;\n" + "\n".join(node_lines + edge_lines) + "\n}"

