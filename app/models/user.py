import uuid

from datetime import datetime

from sqlalchemy import (
    String,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    func
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.db.base import Base


class User(Base):

    __tablename__ = "users"

    __table_args__ = (

        UniqueConstraint(
            "tenant_id",
            "email",
            name="uq_user_tenant_email"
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

    email: Mapped[str] = mapped_column(

        String(255),

        nullable=False

    )

    hashed_password: Mapped[str] = mapped_column(

        String(255),

        nullable=False

    )

    full_name: Mapped[str] = mapped_column(

        String(255),

        nullable=False

    )

    role: Mapped[str] = mapped_column(

        String(50),

        default="user",

        nullable=False

    )

    is_active: Mapped[bool] = mapped_column(

        default=True,

        nullable=False

    )

    created_at: Mapped[datetime] = mapped_column(

        DateTime(timezone=True),

        server_default=func.now(),

        nullable=False

    )

    tenant = relationship(

        "Tenant",

        back_populates="users"

    )

    documents = relationship(

        "Document",

        back_populates="created_by"

    )