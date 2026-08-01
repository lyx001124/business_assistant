from pathlib import Path

from agent.tools.chroma_docs import ChromaDocumentStore, chunk_text, hash_embedding


def test_embedding_is_stable_and_normalized() -> None:
    first = hash_embedding("订单 API 参数")
    assert first == hash_embedding("订单 API 参数")
    assert len(first) == 384


def test_chunking_overlaps() -> None:
    chunks = chunk_text("x" * 2000, size=500, overlap=50)
    assert len(chunks) > 3
    assert all(len(chunk) <= 500 for chunk in chunks)


def test_reindex_and_search(tmp_path: Path) -> None:
    docs_path = tmp_path / "docs"
    docs_path.mkdir()
    (docs_path / "orders.md").write_text(
        "# 查询订单\nGET /api/v1/business/orders\n参数 customer_id 和 status。",
        encoding="utf-8",
    )
    store = ChromaDocumentStore(tmp_path / "chroma", docs_path)
    result = store.reindex()
    assert result == {"files": 1, "chunks": 1}
    matches = store.search("订单接口参数")
    assert matches[0]["metadata"]["source"] == "orders.md"


def test_lexical_reranking_prefers_matching_source(tmp_path: Path) -> None:
    docs_path = tmp_path / "docs"
    docs_path.mkdir()
    (docs_path / "orders.md").write_text("订单列表 API 的分页和状态参数", encoding="utf-8")
    (docs_path / "products.md").write_text("商品列表 API 的库存参数", encoding="utf-8")
    store = ChromaDocumentStore(tmp_path / "chroma", docs_path)
    store.reindex()
    assert store.search("get_orders 接口参数")[0]["metadata"]["source"] == "orders.md"


def test_search_limits_chroma_candidates(tmp_path: Path) -> None:
    docs_path = tmp_path / "docs"
    docs_path.mkdir()
    for index in range(40):
        (docs_path / f"doc-{index}.md").write_text(f"订单文档 {index}", encoding="utf-8")
    store = ChromaDocumentStore(tmp_path / "chroma", docs_path, candidate_limit=12)
    store.reindex()
    original_query = store.collection.query
    captured: dict[str, int] = {}

    def query(**kwargs):
        captured["n_results"] = kwargs["n_results"]
        return original_query(**kwargs)

    store.collection.query = query
    store.search("订单")
    assert captured["n_results"] == 12
