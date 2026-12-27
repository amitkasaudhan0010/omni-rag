from collections import OrderedDict
from hashlib import sha256
from uuid import UUID

from app.embeddings.config import EmbeddingConfig


class EmbeddingCache:

    def __init__(self, config: EmbeddingConfig):

        self.config = config

        self._cache: OrderedDict[
            str, list[float]
        ] = OrderedDict()

    def make_key(
        self,
        text: str,
        tenant_id: UUID,
    ) -> str:

        content_hash = sha256(
            text.encode("utf-8")
        ).hexdigest()

        return ":".join([
            str(tenant_id),
            self.config.provider,
            self.config.model_name,
            self.config.model_version,
            str(self.config.dimensions),
            str(self.config.normalize),
            content_hash,
        ])

    def get(self, key: str) -> list[float] | None:

        if not self.config.cache_enabled:
            return None

        if key not in self._cache:
            return None

        self._cache.move_to_end(key)

        return self._cache[key].copy()

    def set(
        self,
        key: str,
        vector: list[float],
    ) -> None:

        if not self.config.cache_enabled:
            return

        self._cache[key] = vector.copy()

        self._cache.move_to_end(key)

        while (
            len(self._cache)
            > self.config.cache_max_entries
        ):
            self._cache.popitem(last=False)