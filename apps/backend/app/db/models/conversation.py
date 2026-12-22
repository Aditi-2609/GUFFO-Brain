
import uuid
from datetime import datetime
from typing import TYPE_CHECKING, Any

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    String,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base

if TYPE_CHECKING:
    from app.db.models.customer import Customer
    from app.db.models.message import Message


class Conversation(Base):
    __tablename__ = "conversations"

    __table_args__ = (
        CheckConstraint(
            "channel IN ('web', 'whatsapp', 'sms', 'voice', 'api')",
            name="ck_conversations_channel",
        ),
        CheckConstraint(
            "status IN ('active', 'waiting', 'escalated', 'closed')",
            name="ck_conversations_status",
        ),
        Index("ix_conversations_customer_id", "customer_id"),
        Index("ix_conversations_channel", "channel"),
        Index("ix_conversations_status", "status"),
        Index("ix_conversations_created_at", "created_at"),
    )

    # Primary key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    # Customer reference
    customer_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("customers.id", ondelete="SET NULL"),
        nullable=True,
    )

    # Channel
    channel: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
    )

    # Conversation status
    status: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="active",
        server_default=text("'active'"),
    )

    # Optional subject
    subject: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    # Additional flexible information
    conversation_metadata: Mapped[dict[str, Any]] = mapped_column(
        "metadata",
        JSONB,
        nullable=False,
        default=dict,
        server_default=text("'{}'::jsonb"),
    )

    # Creation timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    # Last update timestamp
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # Relationship with Customer
    customer: Mapped["Customer | None"] = relationship(
        back_populates="conversations",
    )

    # Relationship with Messages
    messages: Mapped[list["Message"]] = relationship(
        back_populates="conversation",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
