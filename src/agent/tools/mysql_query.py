import asyncio
import hashlib
import json
import re
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine


ALLOWED_TABLES = {
    "categories",
    "suppliers",
    "products",
    "product_suppliers",
    "customers",
    "orders",
    "order_items",
    "payments",
    "inventory_movements",
}
METADATA_SCHEMAS = {"information_schema"}
FORBIDDEN_WORDS = {
    "insert",
    "update",
    "delete",
    "drop",
    "alter",
    "truncate",
    "replace",
    "create",
    "grant",
    "revoke",
    "call",
    "execute",
    "load_file",
    "outfile",
    "dumpfile",
    "sleep",
    "benchmark",
}


class SQLSafetyError(ValueError):
    pass


def _strip_comments(sql: str) -> str:
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.S)
    sql = re.sub(r"--[^\r\n]*", " ", sql)
    sql = re.sub(r"#[^\r\n]*", " ", sql)
    return sql.strip()


def validate_readonly_sql(sql: str, max_rows: int = 100) -> str:
    candidate = _strip_comments(sql).rstrip().rstrip(";").strip()
    if not candidate:
        raise SQLSafetyError("SQL 不能为空")
    if ";" in candidate:
        raise SQLSafetyError("禁止执行多条 SQL")
    first = re.match(r"^([a-zA-Z]+)", candidate)
    if not first or first.group(1).lower() not in {"select", "with"}:
        raise SQLSafetyError("只允许 SELECT 或 WITH 查询")
    tokens = set(re.findall(r"\b[a-zA-Z_]+\b", candidate.lower()))
    blocked = sorted(tokens & FORBIDDEN_WORDS)
    if blocked:
        raise SQLSafetyError(f"SQL 包含禁止关键字: {', '.join(blocked)}")

    table_refs = re.findall(r"\b(?:from|join)\s+`?([a-zA-Z_][\w]*)`?", candidate, re.I)
    cte_names = set(re.findall(r"(?:\bwith|,)\s*`?([a-zA-Z_]\w*)`?\s+as\s*\(", candidate, re.I))
    allowed_refs = ALLOWED_TABLES | METADATA_SCHEMAS | {name.lower() for name in cte_names}
    invalid = sorted({table.lower() for table in table_refs} - allowed_refs)
    if invalid:
        raise SQLSafetyError(f"SQL 访问了非白名单表: {', '.join(invalid)}")
    if not table_refs and "select" in tokens and not re.search(r"\bselect\s+(?:1|current_date)", candidate, re.I):
        raise SQLSafetyError("查询必须访问业务表")

    limit = re.search(r"\blimit\s+(\d+)(?:\s*,\s*(\d+))?\s*$", candidate, re.I)
    if limit:
        values = [int(value) for value in limit.groups() if value is not None]
        if values and values[-1] > max_rows:
            candidate = candidate[: limit.start()] + f"LIMIT {max_rows}"
    else:
        candidate += f" LIMIT {max_rows}"
    return candidate


class MySQLQueryTool:
    def __init__(self, url: str, *, max_rows: int = 100, timeout: int = 15) -> None:
        self.engine: AsyncEngine = create_async_engine(url, pool_pre_ping=True)
        self.max_rows = max_rows
        self.timeout = timeout
        self.cache: Any = None

    def set_cache(self, cache: Any) -> None:
        self.cache = cache

    async def execute(self, sql: str) -> dict[str, Any]:
        safe_sql = validate_readonly_sql(sql, self.max_rows)
        cache_key = f"sql-cache:{hashlib.sha256(safe_sql.encode()).hexdigest()}"
        if self.cache is not None:
            try:
                cached = await self.cache.get(cache_key)
                if cached:
                    payload = json.loads(cached)
                    payload["cached"] = True
                    return payload
            except Exception:
                pass

        async def run() -> dict[str, Any]:
            async with self.engine.connect() as conn:
                result = await conn.execute(text(safe_sql))
                rows = [dict(row) for row in result.mappings().all()]
                return {"sql": safe_sql, "columns": list(result.keys()), "rows": rows, "row_count": len(rows), "cached": False}

        try:
            payload = await asyncio.wait_for(run(), timeout=self.timeout)
            if self.cache is not None:
                try:
                    await self.cache.set(cache_key, json.dumps(payload, ensure_ascii=False, default=str), ex=60)
                except Exception:
                    pass
            return payload
        except TimeoutError as exc:
            raise RuntimeError("SQL 查询超时") from exc

    async def list_schema(self) -> dict[str, Any]:
        schema_sql = """
        SELECT TABLE_NAME, COLUMN_NAME, DATA_TYPE, IS_NULLABLE, COLUMN_KEY
        FROM information_schema.COLUMNS
        WHERE TABLE_SCHEMA = DATABASE()
          AND TABLE_NAME IN ({tables})
        ORDER BY TABLE_NAME, ORDINAL_POSITION
        """.format(tables=", ".join(f"'{name}'" for name in sorted(ALLOWED_TABLES)))
        async with self.engine.connect() as conn:
            result = await conn.execute(text(schema_sql))
            return {"rows": [dict(row) for row in result.mappings().all()]}

    async def ping(self) -> bool:
        try:
            async with self.engine.connect() as conn:
                await conn.execute(text("SELECT 1"))
            return True
        except Exception:
            return False

    async def close(self) -> None:
        await self.engine.dispose()
