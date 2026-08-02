import hashlib
import json
import math
import re
from pathlib import Path
from typing import Any

import chromadb


def hash_embedding(text: str, dimensions: int = 384) -> list[float]:
    vector = [0.0] * dimensions
    normalized = text.lower()
    tokens = re.findall(r"[a-z0-9_./{}:-]+", normalized)
    for sequence in re.findall(r"[\u4e00-\u9fff]+", normalized):
        tokens.extend(sequence)
        tokens.extend(sequence[index : index + 2] for index in range(len(sequence) - 1))
    for token in tokens:
        digest = hashlib.sha256(token.encode("utf-8")).digest()
        index = int.from_bytes(digest[:4], "big") % dimensions
        vector[index] += -1.0 if digest[4] & 1 else 1.0
    norm = math.sqrt(sum(value * value for value in vector)) or 1.0
    return [value / norm for value in vector]


def chunk_text(text: str, size: int = 900, overlap: int = 120) -> list[str]:
    clean = text.strip()
    if not clean:
        return []
    chunks: list[str] = []
    start = 0
    while start < len(clean):
        end = min(start + size, len(clean))
        chunks.append(clean[start:end])
        if end == len(clean):
            break
        start = max(start + 1, end - overlap)
    return chunks


def lexical_features(text: str) -> set[str]:
    normalized = text.lower()
    features = set(re.findall(r"[a-z0-9_./{}:-]+", normalized))
    for sequence in re.findall(r"[\u4e00-\u9fff]+", normalized):
        features.update(sequence)
        features.update(sequence[index : index + 2] for index in range(len(sequence) - 1))
    return features


def _normalized_terms(text: str) -> list[str]:
    """Tokenize API names, paths, Chinese terms, and common business synonyms."""
    normalized = text.lower().replace("-", "_")
    terms = re.findall(r"[a-z0-9_./{}:]+", normalized)
    for sequence in re.findall(r"[\u4e00-\u9fff]+", normalized):
        terms.extend(sequence)
        terms.extend(sequence[index : index + 2] for index in range(len(sequence) - 1))
    expanded: list[str] = []
    synonyms = {
        "订单数": "订单数量",
        "订单数量": "订单数",
        "存货": "库存",
        "商品": "产品",
        "产品": "商品",
        "参数": "input",
        "接口": "api",
    }
    for term in terms:
        expanded.append(term)
        if term in synonyms:
            expanded.append(synonyms[term])
        if "_" in term:
            expanded.extend(part for part in term.split("_") if part)
    return expanded


def _bm25_score(query_terms: list[str], document_terms: list[str], document_count: int, avg_length: float, document_frequencies: dict[str, int]) -> float:
    if not query_terms or not document_terms:
        return 0.0
    counts: dict[str, int] = {}
    for term in document_terms:
        counts[term] = counts.get(term, 0) + 1
    k1, b = 1.5, 0.75
    length = len(document_terms)
    score = 0.0
    for term in set(query_terms):
        tf = counts.get(term, 0)
        if not tf:
            continue
        df = document_frequencies.get(term, 0)
        idf = math.log(1 + (document_count - df + 0.5) / (df + 0.5))
        score += idf * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * length / max(avg_length, 1)))
    return score


class ChromaDocumentStore:
    collection_name = "api_documents"

    def __init__(self, path: Path, docs_path: Path, embedding_provider: str = "hash", embedding_model: str = "text-embedding-3-small", api_key: str = "", base_url: str = "", *, candidate_limit: int = 30, retrieval_mode: str = "baseline") -> None:
        self.path = Path(path)
        self.docs_path = Path(docs_path)
        self.embedding_provider = embedding_provider.lower().strip()
        self.embedding_model = embedding_model
        self.candidate_limit = candidate_limit
        self.retrieval_mode = retrieval_mode.lower().strip()
        if self.retrieval_mode not in {"baseline", "hybrid"}:
            raise ValueError("retrieval_mode must be baseline or hybrid")
        self._lexical_index: list[dict[str, Any]] = []
        self._query_lexical_cache: dict[str, float] = {}
        self.embedding_client = None
        if self.embedding_provider == "openai" and api_key:
            from langchain_openai import OpenAIEmbeddings

            self.embedding_client = OpenAIEmbeddings(model=embedding_model, api_key=api_key, base_url=base_url or None)
        self.path.mkdir(parents=True, exist_ok=True)
        self.client = chromadb.PersistentClient(path=str(self.path))
        self.collection = self.client.get_or_create_collection(
            self.collection_name, metadata={"hnsw:space": "cosine"}
        )
        self._load_lexical_index()

    def reindex(self) -> dict[str, int]:
        try:
            self.client.delete_collection(self.collection_name)
        except Exception:
            pass
        self.collection = self.client.get_or_create_collection(
            self.collection_name, metadata={"hnsw:space": "cosine"}
        )
        ids: list[str] = []
        docs: list[str] = []
        metas: list[dict[str, Any]] = []
        embeddings: list[list[float]] = []
        files = [path for path in self.docs_path.rglob("*") if path.suffix.lower() in {".md", ".json"}]
        for path in files:
            text = path.read_text(encoding="utf-8")
            if path.suffix.lower() == ".json":
                try:
                    text = json.dumps(json.loads(text), ensure_ascii=False, indent=2)
                except json.JSONDecodeError:
                    pass
            relative = path.relative_to(self.docs_path).as_posix()
            method = ""
            route = ""
            permission = "business.read"
            method_match = re.search(r"\b(GET|POST|PUT|PATCH|DELETE)\b", text, re.I)
            path_match = re.search(r"(/api(?:/v\d+)?/[\w/{}/.-]+)", text)
            permission_match = re.search(r"permission\s*[:：]\s*([\w.:-]+)", text, re.I)
            if method_match:
                method = method_match.group(1).upper()
            if path_match:
                route = path_match.group(1)
            if permission_match:
                permission = permission_match.group(1)
            for index, chunk in enumerate(chunk_text(text)):
                ids.append(hashlib.sha1(f"{relative}:{index}".encode()).hexdigest())
                docs.append(chunk)
                metas.append({"source": relative, "doc_type": "api" if "api" in relative.lower() else "business", "method": method, "path": route, "permission": permission})
                embeddings.append([])
        if docs:
            embeddings = self._embed_documents(docs)
        if ids:
            self.collection.add(ids=ids, documents=docs, metadatas=metas, embeddings=embeddings)
        self._rebuild_lexical_index(docs, metas)
        return {"files": len(files), "chunks": len(ids)}

    def search(self, query: str, limit: int = 5) -> list[dict[str, Any]]:
        if self.collection.count() == 0:
            return []
        result = self.collection.query(
            query_embeddings=[self._embed_query(query)],
            n_results=min(self.collection.count(), self.candidate_limit),
        )
        documents = result.get("documents", [[]])[0]
        metadatas = result.get("metadatas", [[]])[0]
        distances = result.get("distances", [[]])[0]
        query_features = lexical_features(query)
        ranked = []
        candidate_keys: set[tuple[str, str]] = set()
        for doc, meta, distance in zip(documents, metadatas, distances, strict=True):
            metadata = meta or {}
            candidate_keys.add((str(metadata.get("source", "")), doc))
            candidate = f"{doc} {metadata.get('source', '')} {metadata.get('path', '')}"
            overlap = len(query_features & lexical_features(candidate)) / max(len(query_features), 1)
            semantic = max(-1.0, 1 - float(distance))
            source_stem = Path(str(metadata.get("source", ""))).stem.lower()
            source_bonus = 0.25 if source_stem and source_stem in query.lower() else 0.0
            if self.retrieval_mode == "hybrid":
                lexical = self._hybrid_lexical_score(query, metadata, doc)
                semantic = max(0.0, semantic)
                score = 0.45 * semantic + 0.35 * lexical + 0.20 * self._metadata_score(query, metadata)
            else:
                score = 0.65 * overlap + 0.25 * semantic + source_bonus
            ranked.append(
                {
                    "content": doc,
                    "metadata": metadata,
                    "score": round(score, 4),
                }
            )
        if self.retrieval_mode == "hybrid" and self._lexical_index:
            lexical_candidates = sorted(
                self._lexical_index,
                key=lambda entry: _bm25_score(query_terms := _normalized_terms(query), entry["terms"], len(self._lexical_index), entry["avg_length"], entry["document_frequencies"]),
                reverse=True,
            )[: self.candidate_limit]
            for entry in lexical_candidates:
                metadata = entry["metadata"]
                key = (str(metadata.get("source", "")), entry["document"])
                if key in candidate_keys:
                    continue
                candidate_keys.add(key)
                ranked.append({
                    "content": entry["document"],
                    "metadata": metadata,
                    "score": round(0.35 * self._hybrid_lexical_score(query, metadata, entry["document"]) + 0.20 * self._metadata_score(query, metadata), 4),
                })
        ranked.sort(key=lambda item: item["score"], reverse=True)
        selected: list[dict[str, Any]] = []
        seen_sources: set[str] = set()
        for item in ranked:
            source = str(item["metadata"].get("source", ""))
            if self.retrieval_mode == "hybrid" and source in seen_sources and len(selected) < limit - 1:
                continue
            selected.append(item)
            seen_sources.add(source)
            if len(selected) >= limit:
                break
        return selected

    def _rebuild_lexical_index(self, docs: list[str], metas: list[dict[str, Any]]) -> None:
        self._lexical_index = []
        self._query_lexical_cache.clear()
        frequencies: dict[str, int] = {}
        for doc, metadata in zip(docs, metas, strict=True):
            terms = _normalized_terms(f"{doc} {metadata.get('source', '')} {metadata.get('path', '')}")
            unique = set(terms)
            for term in unique:
                frequencies[term] = frequencies.get(term, 0) + 1
            self._lexical_index.append({"terms": terms, "frequencies": frequencies, "metadata": metadata, "document": doc})
        if self._lexical_index:
            all_terms = [entry["terms"] for entry in self._lexical_index]
            document_frequencies: dict[str, int] = {}
            for terms in all_terms:
                for term in set(terms):
                    document_frequencies[term] = document_frequencies.get(term, 0) + 1
            avg_length = sum(len(terms) for terms in all_terms) / len(all_terms)
            for entry in self._lexical_index:
                entry["document_frequencies"] = document_frequencies
                entry["avg_length"] = avg_length

    def _load_lexical_index(self) -> None:
        if self.collection.count() == 0:
            self._lexical_index = []
            return
        data = self.collection.get(include=["documents", "metadatas"])
        self._rebuild_lexical_index(data.get("documents") or [], data.get("metadatas") or [])

    def _hybrid_lexical_score(self, query: str, metadata: dict[str, Any], document: str) -> float:
        if not self._lexical_index:
            return 0.0
        query_terms = _normalized_terms(query)
        candidate = next((entry for entry in self._lexical_index if entry["document"] == document and entry["metadata"] == metadata), None)
        if candidate is None:
            return 0.0
        raw = _bm25_score(query_terms, candidate["terms"], len(self._lexical_index), candidate["avg_length"], candidate["document_frequencies"])
        # Saturation keeps BM25 scores comparable without rescanning all 899 chunks per candidate.
        return raw / (raw + 5.0)

    @staticmethod
    def _metadata_score(query: str, metadata: dict[str, Any]) -> float:
        q = set(_normalized_terms(query))
        fields = [str(metadata.get("source", "")), str(metadata.get("path", "")), str(metadata.get("method", ""))]
        tokens = set(_normalized_terms(" ".join(fields)))
        return min(len(q & tokens) / max(len(q), 1) * 2.0, 1.0)

    def _embed_documents(self, documents: list[str]) -> list[list[float]]:
        if self.embedding_client is not None:
            return self.embedding_client.embed_documents(documents)
        return [hash_embedding(document) for document in documents]

    def _embed_query(self, query: str) -> list[float]:
        if self.embedding_client is not None:
            return self.embedding_client.embed_query(query)
        return hash_embedding(query)

    @property
    def provider_ready(self) -> bool:
        return self.embedding_provider == "hash" or self.embedding_client is not None

    def list_documents(self) -> list[dict[str, Any]]:
        data = self.collection.get(include=["metadatas"])
        seen: dict[str, dict[str, Any]] = {}
        for metadata in data.get("metadatas") or []:
            if metadata:
                seen[str(metadata.get("source", "unknown"))] = metadata
        return [{"source": source, **metadata} for source, metadata in sorted(seen.items())]

    def ping(self) -> bool:
        try:
            self.collection.count()
            return True
        except Exception:
            return False
