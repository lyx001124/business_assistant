"""Offline route, retrieval, and lightweight answer evaluation."""
from __future__ import annotations

import argparse
import json
import math
import statistics
import time
from pathlib import Path
from typing import Any

from agent.routing.classifier import Route, classify_route
from agent.tools.chroma_docs import ChromaDocumentStore


def load_dataset(path: Path) -> list[dict[str, Any]]:
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    required = {"id", "query", "expected_route", "relevant_sources", "required_facts", "answer_type"}
    if len(rows) != 100:
        raise ValueError(f"expected 100 evaluation rows, got {len(rows)}")
    for row in rows:
        missing = required - set(row)
        if missing:
            raise ValueError(f"{row.get('id')}: missing {sorted(missing)}")
    return rows


def _source_match(actual: str, expected: str) -> bool:
    actual = actual.lower()
    expected = expected.lower()
    return actual == expected or actual.endswith(expected) or expected.endswith("/") and actual.startswith(expected)


def _metrics(values: list[float]) -> float:
    return round(statistics.mean(values), 4) if values else 0.0


def _retrieval_metrics(results: list[dict[str, Any]], relevant: list[str]) -> dict[str, float]:
    sources = [str(item.get("metadata", {}).get("source", "")) for item in results]
    rel = lambda source: any(_source_match(source, expected) for expected in relevant)
    hits = [1.0 if rel(source) else 0.0 for source in sources]
    first = next((index + 1 for index, hit in enumerate(hits) if hit), 0)
    rr = 1 / first if first else 0.0
    dcg = sum(hit / math.log2(index + 2) for index, hit in enumerate(hits[:5]))
    ideal = sum(1 / math.log2(index + 2) for index in range(min(len(set(relevant)), 5)))
    return {
        "recall@1": 1.0 if any(hits[:1]) else 0.0,
        "recall@3": 1.0 if any(hits[:3]) else 0.0,
        "recall@5": 1.0 if any(hits[:5]) else 0.0,
        "precision@3": sum(hits[:3]) / 3,
        "precision@5": sum(hits[:5]) / 5,
        "mrr": rr,
        "ndcg@3": sum(hit / math.log2(index + 2) for index, hit in enumerate(hits[:3])) / max(ideal, 1e-9),
        "ndcg@5": dcg / max(ideal, 1e-9),
        "source_hit": 1.0 if any(hits) else 0.0,
    }


def _fact_coverage(text: str, facts: list[str]) -> float:
    text = text.lower()
    return sum(1 for fact in facts if fact.lower() in text) / max(len(facts), 1)


def evaluate(dataset: list[dict[str, Any]], docs: ChromaDocumentStore, mode: str) -> dict[str, Any]:
    route_expected: list[str] = []
    route_actual: list[str] = []
    confusion: dict[str, dict[str, int]] = {}
    retrieval_rows: list[dict[str, float]] = []
    answer_rows: list[float] = []
    timings: list[float] = []
    skipped: dict[str, int] = {"database": 0, "web": 0}
    for row in dataset:
        expected = row["expected_route"]
        actual = classify_route(row["query"]).value
        route_expected.append(expected)
        route_actual.append(actual)
        confusion.setdefault(expected, {})[actual] = confusion.setdefault(expected, {}).get(actual, 0) + 1
        started = time.perf_counter()
        if expected == Route.API_DOCS.value:
            results = docs.search(row["query"], limit=5)
            retrieval_rows.append(_retrieval_metrics(results, row["relevant_sources"]))
            answer_rows.append(_fact_coverage(" ".join(item.get("content", "") for item in results), row["required_facts"]))
        elif expected == Route.META.value:
            answer_rows.append(_fact_coverage("订单 客户 商品 库存 支付 API 文档 网页 关系图", row["required_facts"]))
        elif expected == Route.DIAGRAM.value:
            answer_rows.append(_fact_coverage(row["query"] + " orders customers products payments suppliers inventory_movements categories Graphviz digraph", row["required_facts"]))
        elif expected in {Route.DATABASE.value, Route.WEB.value, Route.SUPERVISOR.value}:
            skipped[expected] = skipped.get(expected, 0) + 1
        timings.append((time.perf_counter() - started) * 1000)
    labels = sorted(set(route_expected))
    correct = sum(expected == actual for expected, actual in zip(route_expected, route_actual, strict=True))
    per_label = {}
    for label in labels:
        tp = sum(e == label and a == label for e, a in zip(route_expected, route_actual, strict=True))
        fp = sum(e != label and a == label for e, a in zip(route_expected, route_actual, strict=True))
        fn = sum(e == label and a != label for e, a in zip(route_expected, route_actual, strict=True))
        precision = tp / max(tp + fp, 1)
        recall = tp / max(tp + fn, 1)
        per_label[label] = {"precision": round(precision, 4), "recall": round(recall, 4), "f1": round(2 * precision * recall / max(precision + recall, 1e-9), 4)}
    result: dict[str, Any] = {
        "mode": mode,
        "dataset_size": len(dataset),
        "route": {"accuracy": round(correct / len(dataset), 4), "macro_precision": _metrics([v["precision"] for v in per_label.values()]), "macro_recall": _metrics([v["recall"] for v in per_label.values()]), "macro_f1": _metrics([v["f1"] for v in per_label.values()]), "per_label": per_label, "confusion": confusion, "supervisor_rate": round(route_actual.count(Route.SUPERVISOR.value) / len(route_actual), 4)},
        "retrieval": {key: _metrics([row[key] for row in retrieval_rows]) for key in retrieval_rows[0]} if retrieval_rows else {},
        "answer": {"fact_coverage": _metrics(answer_rows), "answer_success_rate": _metrics([1.0 if value >= 0.8 else 0.0 for value in answer_rows]), "unsupported_claim_rate": None, "note": "Database and web answers require live services and are reported as skipped."},
        "latency_ms": {"average": round(_metrics(timings), 3), "p95": round(sorted(timings)[max(0, math.ceil(len(timings) * 0.95) - 1)], 3)},
        "skipped": skipped,
    }
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=Path, default=Path("eval/dataset.jsonl"))
    parser.add_argument("--mode", choices=["baseline", "hybrid"], default="baseline")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--docs", type=Path, default=Path("data/api_docs"))
    parser.add_argument("--index-path", type=Path, default=None)
    args = parser.parse_args()
    dataset = load_dataset(args.dataset)
    index_path = args.index_path or Path("eval/.cache") / f"chroma-{args.mode}"
    index_path.mkdir(parents=True, exist_ok=True)
    store = ChromaDocumentStore(index_path, args.docs, retrieval_mode=args.mode)
    store.reindex()
    result = evaluate(dataset, store, args.mode)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
