import json
from pathlib import Path

from scripts.evaluate_agent import _retrieval_metrics, load_dataset


def test_dataset_has_100_rows_and_expected_distribution() -> None:
    rows = load_dataset(Path("eval/dataset.jsonl"))
    assert len(rows) == 100
    routes = {route: sum(row["expected_route"] == route for row in rows) for route in {row["expected_route"] for row in rows}}
    assert routes == {"meta": 20, "api_docs": 20, "database": 25, "diagram": 15, "web": 10, "supervisor": 10}


def test_retrieval_metrics_deduplicate_sources() -> None:
    results = [
        {"metadata": {"source": "orders.md"}},
        {"metadata": {"source": "orders.md"}},
        {"metadata": {"source": "products.md"}},
    ]
    metrics = _retrieval_metrics(results, ["products.md"])
    assert metrics["recall@3"] == 1.0
    assert metrics["mrr"] == 1 / 3


def test_dataset_records_are_json_objects() -> None:
    for line in Path("eval/dataset.jsonl").read_text(encoding="utf-8").splitlines():
        assert isinstance(json.loads(line), dict)
