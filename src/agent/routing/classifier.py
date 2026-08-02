from enum import StrEnum


class Route(StrEnum):
    META = "meta"
    API_DOCS = "api_docs"
    DATABASE = "database"
    WEB = "web"
    DIAGRAM = "diagram"
    SUPERVISOR = "supervisor"


META_WORDS = ("你能做什么", "有哪些功能", "介绍一下", "如何使用", "帮助", "能不能查", "支持哪些查询", "可以查询哪些")
API_WORDS = ("接口", "api", "endpoint", "请求参数", "响应结构", "openapi")
DB_WORDS = (
    "数据库",
    "表",
    "订单",
    "商品",
    "库存",
    "客户",
    "供应商",
    "销量",
    "支付",
    "销售额",
)
DIAGRAM_WORDS = ("画出", "流程图", "关系图", "dot", "graphviz", "架构图")
WEB_WORDS = ("搜索网页", "联网查询", "最新消息", "公开技术问题")


def classify_route(message: str) -> Route:
    text = message.strip().lower()
    if any(word in text for word in META_WORDS):
        return Route.META
    route_hits = sum(
        bool(words and any(word in text for word in words))
        for words in (API_WORDS, DB_WORDS, DIAGRAM_WORDS, WEB_WORDS)
    )
    multi_intent = ("并" in text or "同时" in text or "一起" in text or "之后" in text or "综合" in text or "后" in text)
    if route_hits >= 2 and multi_intent:
        return Route.SUPERVISOR
    if any(word in text for word in DIAGRAM_WORDS):
        return Route.DIAGRAM
    if any(word in text for word in API_WORDS):
        return Route.API_DOCS
    if any(word in text for word in DB_WORDS):
        return Route.DATABASE
    if any(word in text for word in WEB_WORDS):
        return Route.WEB
    return Route.SUPERVISOR
