
from datetime import UTC
from uuid import uuid4

import pytest

from app.domain.workflows.models import Workflow
from app.domain.workflows.state_machine import transition_workflow
from app.domain.workflows.states import WorkflowStatus
from app.domain.workflows.transitions import InvalidWorkflowTransitionError


def test_valid_transition_updates_workflow_status():
    workflow = Workflow(conversation_id=uuid4())

    transition_workflow(workflow, WorkflowStatus.CLASSIFYING)

    assert workflow.status == WorkflowStatus.CLASSIFYING


def test_transition_updates_updated_at():
    workflow = Workflow(conversation_id=uuid4())
    previous_updated_at = workflow.updated_at

    transition_workflow(workflow, WorkflowStatus.CLASSIFYING)

    assert workflow.updated_at >= previous_updated_at
    assert workflow.updated_at.tzinfo is UTC


def test_completed_transition_sets_completed_at():
    workflow = Workflow(conversation_id=uuid4())

    transition_workflow(workflow, WorkflowStatus.CLASSIFYING)
    transition_workflow(workflow, WorkflowStatus.ROUTING)
    transition_workflow(workflow, WorkflowStatus.EXECUTING)
    transition_workflow(workflow, WorkflowStatus.COMPLETED)

    assert workflow.completed_at is not None
    assert workflow.completed_at.tzinfo is UTC
    assert workflow.status == WorkflowStatus.COMPLETED


def test_failed_transition_records_error():
    workflow = Workflow(conversation_id=uuid4())

    transition_workflow(workflow, WorkflowStatus.CLASSIFYING)
    transition_workflow(workflow, WorkflowStatus.ROUTING)
    transition_workflow(workflow, WorkflowStatus.EXECUTING)
    transition_workflow(
        workflow,
        WorkflowStatus.FAILED,
        error="External service unavailable",
    )

    assert workflow.status == WorkflowStatus.FAILED
    assert workflow.error == "External service unavailable"


def test_failed_transition_requires_error_description():
    workflow = Workflow(conversation_id=uuid4())

    transition_workflow(workflow, WorkflowStatus.CLASSIFYING)
    transition_workflow(workflow, WorkflowStatus.ROUTING)
    transition_workflow(workflow, WorkflowStatus.EXECUTING)

    with pytest.raises(ValueError):
        transition_workflow(workflow, WorkflowStatus.FAILED)


def test_invalid_transition_does_not_modify_workflow():
    workflow = Workflow(conversation_id=uuid4())
    original_status = workflow.status
    original_updated_at = workflow.updated_at

    with pytest.raises(InvalidWorkflowTransitionError):
        transition_workflow(workflow, WorkflowStatus.COMPLETED)

    assert workflow.status == original_status
    assert workflow.updated_at == original_updated_at


def test_transition_returns_same_workflow_object():
    workflow = Workflow(conversation_id=uuid4())

    result = transition_workflow(workflow, WorkflowStatus.CLASSIFYING)

    assert result is workflow
