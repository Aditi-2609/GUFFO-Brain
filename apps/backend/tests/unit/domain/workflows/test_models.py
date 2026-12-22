
from datetime import UTC
from uuid import uuid4

from app.domain.workflows.models import Workflow
from app.domain.workflows.states import WorkflowStatus


def test_workflow_uses_supplied_conversation_id():
    conversation_id = uuid4()

    workflow = Workflow(conversation_id=conversation_id)

    assert workflow.conversation_id == conversation_id


def test_workflow_generates_unique_ids():
    conversation_id = uuid4()

    workflow_one = Workflow(conversation_id=conversation_id)
    workflow_two = Workflow(conversation_id=conversation_id)

    assert workflow_one.workflow_id != workflow_two.workflow_id


def test_workflow_initial_status_is_received():
    workflow = Workflow(conversation_id=uuid4())

    assert workflow.status == WorkflowStatus.RECEIVED


def test_workflow_context_is_independent():
    workflow_one = Workflow(conversation_id=uuid4())
    workflow_two = Workflow(conversation_id=uuid4())

    workflow_one.context["customer_name"] = "Test Customer"

    assert "customer_name" not in workflow_two.context


def test_workflow_timestamps_are_utc_aware():
    workflow = Workflow(conversation_id=uuid4())

    assert workflow.created_at.tzinfo is UTC
    assert workflow.updated_at.tzinfo is UTC


def test_workflow_optional_fields_default_to_none():
    workflow = Workflow(conversation_id=uuid4())

    assert workflow.current_agent is None
    assert workflow.intent is None
    assert workflow.completed_at is None
    assert workflow.error is None
