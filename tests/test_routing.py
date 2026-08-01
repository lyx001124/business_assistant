import pytest

from agent.routing.classifier import Route, classify_route


@pytest.mark.parametrize(
    ("message", "route"),
    [
        ("你能做什么？", Route.META),
        ("get_orders 接口需要哪些参数？", Route.API_DOCS),
        ("查询库存低于 50 的商品", Route.DATABASE),
        ("画出订单和支付表关系图", Route.DIAGRAM),
        ("帮我查询某个公开技术问题", Route.WEB),
        ("这件事情应该怎么处理", Route.SUPERVISOR),
    ],
)
def test_classify_route(message: str, route: Route) -> None:
    assert classify_route(message) == route

