from datetime import UTC, datetime

from app.domain.workflows.models import Workflow
from app.domain.workflows.states import WorkflowStatus
from app.domain.workflows.transitions import validate_transition


def transition_workflow(
    workflow: Workflow,
    next_status: WorkflowStatus,
    error: str | None = None,
) -> Workflow:
    """Validate and apply a workflow state transition."""

    validate_transition(workflow.status, next_status)

    if next_status == WorkflowStatus.FAILED and not error:
        raise ValueError("An error description is required when a workflow fails.")

    now = datetime.now(UTC)

    workflow.status = next_status
    workflow.updated_at = now

    if next_status == WorkflowStatus.COMPLETED:
        workflow.completed_at = now

    if next_status == WorkflowStatus.FAILED:
        workflow.error = error

    return workflow
