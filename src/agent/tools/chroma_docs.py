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


class ChromaDocumentStore:
    collection_name = "api_documents"

    def __init__(self, path: Path, docs_path: Path, embedding_provider: str = "hash", embedding_model: str = "text-embedding-3-small", api_key: str = "", base_url: str = "", *, candidate_limit: int = 30) -> None:
        self.path = Path(path)
        self.docs_path = Path(docs_path)
        self.embedding_provider = embedding_provider.lower().strip()
        self.embedding_model = embedding_model
        self.candidate_limit = candidate_limit
        self.embedding_client = None
        if self.embedding_provider == "openai" and api_key:
            from langchain_openai import OpenAIEmbeddings

            self.embedding_client = OpenAIEmbeddings(model=embedding_model, api_key=api_key, base_url=base_url or None)
        self.path.mkdir(parents=True, exist_ok=True)
        self.client = chromadb.PersistentClient(path=str(self.path))
        self.collection = self.client.get_or_create_collection(
            self.collection_name, metadata={"hnsw:space": "cosine"}
        )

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
        for doc, meta, distance in zip(documents, metadatas, distances, strict=True):
            metadata = meta or {}
            candidate = f"{doc} {metadata.get('source', '')} {metadata.get('path', '')}"
            overlap = len(query_features & lexical_features(candidate)) / max(len(query_features), 1)
            semantic = max(-1.0, 1 - float(distance))
            source_stem = Path(str(metadata.get("source", ""))).stem.lower()
            source_bonus = 0.25 if source_stem and source_stem in query.lower() else 0.0
            ranked.append(
                {
                    "content": doc,
                    "metadata": metadata,
                    "score": round(0.65 * overlap + 0.25 * semantic + source_bonus, 4),
                }
            )
        return sorted(ranked, key=lambda item: item["score"], reverse=True)[:limit]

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
