import uuid

from datetime import datetime
from sqlalchemy import UniqueConstraint

from sqlalchemy import (
    String,
    DateTime,
    ForeignKey,
    BigInteger,
    JSON,
    func
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.db.base import Base


class Document(Base):

    __tablename__ = "documents"

    __table_args__ = (

    UniqueConstraint(
        "tenant_id",
        "checksum",
        name="uq_document_tenant_checksum"
    ),

)


    id: Mapped[uuid.UUID] = mapped_column(

        primary_key=True,

        default=uuid.uuid4

    )

    tenant_id: Mapped[uuid.UUID] = mapped_column(

        ForeignKey("tenants.id", ondelete="CASCADE"),

        nullable=False,

        index=True

    )

    uploaded_by: Mapped[uuid.UUID] = mapped_column(

        ForeignKey("users.id", ondelete="RESTRICT"),

        nullable=False,

        index=True

    )

    filename: Mapped[str] = mapped_column(

        String(500),

        nullable=False

    )

    file_type: Mapped[str] = mapped_column(

        String(50),

        nullable=False

    )

    mime_type: Mapped[str] = mapped_column(

        String(150),

        nullable=False

    )

    file_size: Mapped[int] = mapped_column(

        BigInteger,

        nullable=False

    )

    storage_key: Mapped[str] = mapped_column(

        String(1000),

        nullable=False

    )

    checksum: Mapped[str] = mapped_column(

        String(64),

        nullable=False

    )

    status: Mapped[str] = mapped_column(

        String(50),

        default="uploaded",

        nullable=False,

        index=True

    )

    metadata_json: Mapped[dict] = mapped_column(

        JSON,

        default=dict,

        nullable=False

    )

    created_at: Mapped[datetime] = mapped_column(

        DateTime(timezone=True),

        server_default=func.now(),

        nullable=False

    )

    updated_at: Mapped[datetime] = mapped_column(

        DateTime(timezone=True),

        server_default=func.now(),

        onupdate=func.now(),

        nullable=False

    )

    tenant = relationship(

        "Tenant",

        back_populates="documents"

    )

    created_by = relationship(

        "User",

        back_populates="documents"

    )