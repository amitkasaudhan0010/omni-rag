import uuid

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DocumentResponse(BaseModel):

    id: uuid.UUID

    filename: str

    file_type: str

    mime_type: str

    file_size: int

    status: str

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )