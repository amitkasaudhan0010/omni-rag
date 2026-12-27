from typing import Literal

from pydantic import BaseModel, Field


class EmbeddingConfig(BaseModel):

    provider: Literal["local", "openai"] = "local"

    model_name: str = "BAAI/bge-small-en-v1.5"

    model_version: str = "v1.5"

    dimensions: int = Field(default=384, gt=0)

    batch_size: int = Field(default=32, gt=0)

    device: str = "cpu"

    normalize: bool = True

    cache_enabled: bool = True

    cache_max_entries: int = Field(
        default=10000,
        gt=0,
    )