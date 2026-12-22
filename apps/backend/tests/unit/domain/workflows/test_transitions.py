import pytest

from app.domain.workflows.states import WorkflowStatus
from app.domain.workflows.transitions import (
    InvalidWorkflowTransitionError,
    validate_transition,
)


@pytest.mark.parametrize(
    ("current_status", "next_status"),
    [
        (WorkflowStatus.RECEIVED, WorkflowStatus.CLASSIFYING),
        (WorkflowStatus.CLASSIFYING, WorkflowStatus.ROUTING),
        (WorkflowStatus.ROUTING, WorkflowStatus.EXECUTING),
        (WorkflowStatus.EXECUTING, WorkflowStatus.COMPLETED),
        (
            WorkflowStatus.EXECUTING,
            WorkflowStatus.WAITING_FOR_CUSTOMER,
        ),
        (WorkflowStatus.EXECUTING, WorkflowStatus.WAITING_FOR_TOOL),
        (WorkflowStatus.EXECUTING, WorkflowStatus.ESCALATED),
        (WorkflowStatus.WAITING_FOR_CUSTOMER, WorkflowStatus.CLASSIFYING),
        (WorkflowStatus.WAITING_FOR_TOOL, WorkflowStatus.EXECUTING),
        (WorkflowStatus.ESCALATED, WorkflowStatus.EXECUTING),
        (WorkflowStatus.ESCALATED, WorkflowStatus.COMPLETED),
    ],
)
def test_valid_workflow_transitions(current_status, next_status):
    validate_transition(current_status, next_status)


@pytest.mark.parametrize(
    ("current_status", "next_status"),
    [
        (WorkflowStatus.RECEIVED, WorkflowStatus.COMPLETED),
        (WorkflowStatus.RECEIVED, WorkflowStatus.EXECUTING),
        (WorkflowStatus.CLASSIFYING, WorkflowStatus.COMPLETED),
        (WorkflowStatus.ROUTING, WorkflowStatus.COMPLETED),
        (WorkflowStatus.COMPLETED, WorkflowStatus.EXECUTING),
        (WorkflowStatus.FAILED, WorkflowStatus.EXECUTING),
        (WorkflowStatus.CANCELLED, WorkflowStatus.EXECUTING),
    ],
)
def test_invalid_workflow_transitions(current_status, next_status):
    with pytest.raises(InvalidWorkflowTransitionError):
        validate_transition(current_status, next_status)


@pytest.mark.parametrize(
    "terminal_status",
    [
        WorkflowStatus.COMPLETED,
        WorkflowStatus.FAILED,
        WorkflowStatus.CANCELLED,
    ],
)
def test_terminal_states_reject_all_transitions(terminal_status):
    for next_status in WorkflowStatus:
        with pytest.raises(InvalidWorkflowTransitionError):
            validate_transition(terminal_status, next_status)
