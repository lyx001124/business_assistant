import pytest

from agent.tools.mysql_query import SQLSafetyError, validate_readonly_sql


def test_adds_and_caps_limit() -> None:
    assert validate_readonly_sql("SELECT * FROM products", 10).endswith("LIMIT 10")
    assert validate_readonly_sql("SELECT * FROM products LIMIT 500", 20).endswith("LIMIT 20")


def test_allows_cte_over_business_table() -> None:
    sql = validate_readonly_sql("WITH recent AS (SELECT * FROM orders) SELECT * FROM recent", 25)
    assert sql.endswith("LIMIT 25")


@pytest.mark.parametrize(
    "sql",
    [
        "DELETE FROM products",
        "SELECT * FROM users",
        "SELECT * FROM products; DROP TABLE products",
        "SELECT sleep(5) FROM products",
        "SELECT * FROM products INTO OUTFILE '/tmp/x'",
    ],
)
def test_rejects_unsafe_sql(sql: str) -> None:
    with pytest.raises(SQLSafetyError):
        validate_readonly_sql(sql)

