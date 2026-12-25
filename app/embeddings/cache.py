import hashlib
import json
from typing import Any


class EmbeddingCache:
    def __init__(self):
        self._cache: dict[str, list[float]] = {}

    def _hash_text(self, text: str) -> str:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    def get(self, text: str) -> list[float] | None:
        return self._cache.get(self._hash_text(text))

    def set(self, text: str, embedding: list[float]) -> None:
        self._cache[self._hash_text(text)] = embedding

    def clear(self) -> None:
        self._cache.clear()
