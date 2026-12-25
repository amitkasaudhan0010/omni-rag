from pydantic import BaseModel, Field, model_validator


class ChunkingConfig(BaseModel):
    chunk_size: int = 500
    chunk_overlap: int = 50
    parent_size: int = 1500
    parent_overlap: int = 150
    child_size: int = 400
    child_overlap: int = 40

    DEFAULT_CHUNK_SIZE: int = 500
    DEFAULT_CHUNK_OVERLAP: int = 50
    PARENT_CHUNK_SIZE: int = 1500
    PARENT_CHUNK_OVERLAP: int = 150
    CHILD_CHUNK_SIZE: int = 400
    CHILD_CHUNK_OVERLAP: int = 40

    @model_validator(mode="after")
    def validate_overlap(self) -> "ChunkingConfig":
        if self.chunk_overlap >= self.chunk_size:
            raise ValueError("chunk_overlap must be less than chunk_size")
        if self.parent_overlap >= self.parent_size:
            raise ValueError("parent_overlap must be less than parent_size")
        if self.child_overlap >= self.child_size:
            raise ValueError("child_overlap must be less than child_size")
        return self


chunking_config = ChunkingConfig()
