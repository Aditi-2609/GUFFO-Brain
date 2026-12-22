
from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any
from uuid import UUID, uuid4

from app.domain.workflows.states import WorkflowStatus


@dataclass(slots=True)
class Workflow:
    conversation_id: UUID
    workflow_id: UUID = field(default_factory=uuid4)
    status: WorkflowStatus = WorkflowStatus.RECEIVED
    current_agent: str | None = None
    intent: str | None = None
    context: dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    completed_at: datetime | None = None
    error: str | None = None
