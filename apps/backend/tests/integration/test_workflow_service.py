
from uuid import uuid4

import pytest

from app.db.models.conversation import Conversation
from app.db.models.workflow import WorkflowRecord
from app.domain.workflows.states import WorkflowStatus
from app.domain.workflows.transitions import InvalidWorkflowTransitionError
from app.services.workflow_service import (
    WorkflowConflictError,
    WorkflowNotFoundError,
    create_workflow,
    get_workflow,
    list_workflows,
    update_workflow_status,
)


def test_create_and_retrieve_workflow(db_session):
    # Arrange
    conversation = Conversation(channel="web")
    db_session.add(conversation)
    db_session.flush()

    conversation_id = conversation.id

    # Act
    workflow = create_workflow(
        db=db_session,
        conversation_id=conversation_id,
        intent="order_status",
        current_agent="general_support",
        context={"order_number": "ORD-1001"},
    )

    workflow_id = workflow.workflow_id

    db_session.expire_all()
    retrieved_workflow = get_workflow(db_session, workflow_id)

    # Assert
    assert retrieved_workflow is not None
    assert retrieved_workflow.workflow_id == workflow_id
    assert retrieved_workflow.conversation_id == conversation_id
    assert retrieved_workflow.status == WorkflowStatus.RECEIVED.value
    assert retrieved_workflow.intent == "order_status"
    assert retrieved_workflow.current_agent == "general_support"
    assert retrieved_workflow.workflow_context == {
        "order_number": "ORD-1001"
    }


def test_list_workflows_by_conversation(db_session):
    # Arrange
    conversation = Conversation(channel="web")
    db_session.add(conversation)
    db_session.flush()

    conversation_id = conversation.id

    create_workflow(
        db_session,
        conversation_id,
        intent="order_status",
    )

    create_workflow(
        db_session,
        conversation_id,
        intent="refund_request",
    )

    # Act
    workflows = list_workflows(
        db=db_session,
        conversation_id=conversation_id,
    )

    # Assert
    assert len(workflows) == 2
    assert all(
        workflow.conversation_id == conversation_id
        for workflow in workflows
    )


def test_get_nonexistent_workflow_returns_none(db_session):
    workflow = get_workflow(db_session, uuid4())

    assert workflow is None


def test_update_workflow_status(db_session):
    conversation = Conversation(channel="web")
    db_session.add(conversation)
    db_session.flush()

    workflow = create_workflow(
        db_session,
        conversation.id,
        intent="order_status",
    )

    updated = update_workflow_status(
        db_session,
        workflow.workflow_id,
        WorkflowStatus.CLASSIFYING,
    )

    assert updated.status == WorkflowStatus.CLASSIFYING.value


def test_update_workflow_rejects_invalid_transition(db_session):
    conversation = Conversation(channel="web")
    db_session.add(conversation)
    db_session.flush()

    workflow = create_workflow(db_session, conversation.id)

    with pytest.raises(InvalidWorkflowTransitionError):
        update_workflow_status(
            db_session,
            workflow.workflow_id,
            WorkflowStatus.COMPLETED,
        )

    db_session.refresh(workflow)

    assert workflow.status == WorkflowStatus.RECEIVED.value


def test_failed_workflow_requires_error(db_session):
    conversation = Conversation(channel="web")
    db_session.add(conversation)
    db_session.flush()

    workflow = create_workflow(db_session, conversation.id)

    update_workflow_status(
        db_session,
        workflow.workflow_id,
        WorkflowStatus.CLASSIFYING,
    )

    with pytest.raises(ValueError):
        update_workflow_status(
            db_session,
            workflow.workflow_id,
            WorkflowStatus.FAILED,
        )

    db_session.refresh(workflow)

    assert workflow.status == WorkflowStatus.CLASSIFYING.value


def test_failed_workflow_records_error(db_session):
    conversation = Conversation(channel="web")
    db_session.add(conversation)
    db_session.flush()

    workflow = create_workflow(db_session, conversation.id)

    update_workflow_status(
        db_session,
        workflow.workflow_id,
        WorkflowStatus.CLASSIFYING,
    )

    updated = update_workflow_status(
        db_session,
        workflow.workflow_id,
        WorkflowStatus.FAILED,
        error="External service unavailable",
    )

    assert updated.status == WorkflowStatus.FAILED.value
    assert updated.error == "External service unavailable"


def test_completed_workflow_records_completion_time(db_session):
    conversation = Conversation(channel="web")
    db_session.add(conversation)
    db_session.flush()

    workflow = create_workflow(db_session, conversation.id)

    for status in (
        WorkflowStatus.CLASSIFYING,
        WorkflowStatus.ROUTING,
        WorkflowStatus.EXECUTING,
        WorkflowStatus.COMPLETED,
    ):
        updated = update_workflow_status(
            db_session,
            workflow.workflow_id,
            status,
        )

    assert updated.status == WorkflowStatus.COMPLETED.value
    assert updated.completed_at is not None


def test_update_nonexistent_workflow_raises_error(db_session):
    with pytest.raises(WorkflowNotFoundError):
        update_workflow_status(
            db_session,
            uuid4(),
            WorkflowStatus.CLASSIFYING,
        )


def test_concurrent_workflow_update_rejects_stale_session(
    concurrent_sessions,
):
    session_one, session_two = concurrent_sessions

    # Create and commit test records so both independent sessions
    # can read the same workflow.
    conversation = Conversation(channel="web")
    session_one.add(conversation)
    session_one.flush()

    workflow = create_workflow(
        db=session_one,
        conversation_id=conversation.id,
        intent="order_status",
    )

    workflow_id = workflow.workflow_id
    conversation_id = conversation.id

    try:
        # Both sessions load the same workflow version.
        workflow_one = get_workflow(session_one, workflow_id)
        workflow_two = get_workflow(session_two, workflow_id)

        assert workflow_one is not None
        assert workflow_two is not None
        assert workflow_one.version == workflow_two.version

        # Session one commits its update.
        updated = update_workflow_status(
            db=session_one,
            workflow_id=workflow_id,
            next_status=WorkflowStatus.CLASSIFYING,
        )

        assert updated.status == WorkflowStatus.CLASSIFYING.value

        # Session two attempts to update using its stale version.
        with pytest.raises(WorkflowConflictError):
            update_workflow_status(
                db=session_two,
                workflow_id=workflow_id,
                next_status=WorkflowStatus.CANCELLED,
            )

        # Verify that session one's committed state remains intact.
        session_one.expire_all()

        persisted_workflow = get_workflow(
            session_one,
            workflow_id,
        )

        assert persisted_workflow is not None
        assert persisted_workflow.status == WorkflowStatus.CLASSIFYING.value

    finally:
        # Clean up committed test records.
        session_two.rollback()

        workflow_record = session_one.get(
            WorkflowRecord,
            workflow_id,
        )

        if workflow_record is not None:
            session_one.delete(workflow_record)

        conversation_record = session_one.get(
            Conversation,
            conversation_id,
        )

        if conversation_record is not None:
            session_one.delete(conversation_record)

        session_one.commit()
