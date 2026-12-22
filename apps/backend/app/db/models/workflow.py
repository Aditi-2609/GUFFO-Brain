
import uuid
from datetime import datetime
from typing import TYPE_CHECKING, Any

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base

if TYPE_CHECKING:
    from app.db.models.conversation import Conversation


class WorkflowRecord(Base):
    __tablename__ = "workflows"

    __table_args__ = (
        CheckConstraint(
            "status IN ("
            "'received', 'classifying', 'routing', 'executing', "
            "'waiting_for_customer', 'waiting_for_tool', 'escalated', "
            "'completed', 'failed', 'cancelled'"
            ")",
            name="ck_workflows_status",
        ),
        CheckConstraint(
            "version >= 1",
            name="ck_workflows_version_positive",
        ),
        Index("ix_workflows_conversation_id", "conversation_id"),
        Index("ix_workflows_status", "status"),
        Index("ix_workflows_created_at", "created_at"),
    )

    workflow_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    conversation_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("conversations.id", ondelete="RESTRICT"),
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        default="received",
        server_default=text("'received'"),
    )

    current_agent: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    intent: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    workflow_context: Mapped[dict[str, Any]] = mapped_column(
        "context",
        JSONB,
        nullable=False,
        default=dict,
        server_default=text("'{}'::jsonb"),
    )

    error: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    version: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1,
        server_default=text("1"),
    )

    __mapper_args__ = {
        "version_id_col": version,
    }

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    conversation: Mapped["Conversation"] = relationship()
