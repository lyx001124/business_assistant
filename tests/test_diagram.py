from agent.tools.diagram import generate_relationship_dot


def test_relationship_dot() -> None:
    dot = generate_relationship_dot("画出客户、订单、支付表关系图")
    assert dot.startswith("digraph BusinessSchema")
    assert '"customers" -> "orders"' in dot
    assert '"orders" -> "payments"' in dot

