
from app.domain.workflows.states import WorkflowStatus

ALLOWED_TRANSITIONS: dict[WorkflowStatus, set[WorkflowStatus]] = {
    WorkflowStatus.RECEIVED: {
        WorkflowStatus.CLASSIFYING,
        WorkflowStatus.CANCELLED,
    },
    WorkflowStatus.CLASSIFYING: {
        WorkflowStatus.ROUTING,
        WorkflowStatus.FAILED,
        WorkflowStatus.CANCELLED,
    },
    WorkflowStatus.ROUTING: {
        WorkflowStatus.EXECUTING,
        WorkflowStatus.FAILED,
        WorkflowStatus.CANCELLED,
    },
    WorkflowStatus.EXECUTING: {
        WorkflowStatus.COMPLETED,
        WorkflowStatus.WAITING_FOR_CUSTOMER,
        WorkflowStatus.WAITING_FOR_TOOL,
        WorkflowStatus.ESCALATED,
        WorkflowStatus.FAILED,
        WorkflowStatus.CANCELLED,
    },
    WorkflowStatus.WAITING_FOR_CUSTOMER: {
        WorkflowStatus.CLASSIFYING,
        WorkflowStatus.CANCELLED,
    },
    WorkflowStatus.WAITING_FOR_TOOL: {
        WorkflowStatus.EXECUTING,
        WorkflowStatus.FAILED,
        WorkflowStatus.CANCELLED,
    },
    WorkflowStatus.ESCALATED: {
        WorkflowStatus.EXECUTING,
        WorkflowStatus.COMPLETED,
        WorkflowStatus.FAILED,
        WorkflowStatus.CANCELLED,
    },
    WorkflowStatus.COMPLETED: set(),
    WorkflowStatus.FAILED: set(),
    WorkflowStatus.CANCELLED: set(),
}


class InvalidWorkflowTransitionError(ValueError):
    """Raised when a workflow transition is not permitted."""


def validate_transition(
    current_status: WorkflowStatus,
    next_status: WorkflowStatus,
) -> None:
    """Validate whether a workflow can move to the requested next state."""
    allowed_statuses = ALLOWED_TRANSITIONS[current_status]

    if next_status not in allowed_statuses:
        raise InvalidWorkflowTransitionError(
            f"Transition from '{current_status.value}' "
            f"to '{next_status.value}' is not allowed."
        )
