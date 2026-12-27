from pydantic import BaseModel, Field, model_validator


class ChunkingConfig(BaseModel):

    chunk_size: int = Field(
        default=500, gt=0
    )

    chunk_overlap: int = Field(
        default=75, ge=0
    )

    parent_size: int = Field(
        default=1500, gt=0
    )

    child_size: int = Field(
        default=350, gt=0
    )

    child_overlap: int = Field(
        default=50, ge=0
    )

    encoding_name: str = "cl100k_base"

    @model_validator(mode="after")
    def validate_sizes(self):

        if self.chunk_overlap >= self.chunk_size:
            raise ValueError(
                "Chunk overlap must be smaller than chunk size"
            )

        if self.child_overlap >= self.child_size:
            raise ValueError(
                "Child overlap must be smaller than child size"
            )

        if self.child_size > self.parent_size:
            raise ValueError(
                "Child size cannot exceed parent size"
            )

        return self