from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.orm.exc import StaleDataError

from app.db.models.workflow import WorkflowRecord
from app.domain.workflows.models import Workflow
from app.domain.workflows.state_machine import transition_workflow
from app.domain.workflows.states import WorkflowStatus


class WorkflowNotFoundError(Exception):
    """Raised when a workflow does not exist."""


class WorkflowConflictError(Exception):
    """Raised when a workflow was modified by another transaction."""

def create_workflow(
    db: Session,
    conversation_id: UUID,
    intent: str | None = None,
    current_agent: str | None = None,
    context: dict | None = None,
) -> WorkflowRecord:
    workflow = WorkflowRecord(
        conversation_id=conversation_id,
        intent=intent,
        current_agent=current_agent,
        workflow_context=context or {},
    )

    try:
        db.add(workflow)
        db.commit()
        db.refresh(workflow)
    except Exception:
        db.rollback()
        raise

    return workflow


def get_workflow(
    db: Session,
    workflow_id: UUID,
) -> WorkflowRecord | None:
    return db.get(WorkflowRecord, workflow_id)


def list_workflows(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    conversation_id: UUID | None = None,
    status: str | None = None,
) -> list[WorkflowRecord]:
    statement = select(WorkflowRecord)

    if conversation_id is not None:
        statement = statement.where(
            WorkflowRecord.conversation_id == conversation_id
        )

    if status is not None:
        statement = statement.where(WorkflowRecord.status == status)

    statement = (
        statement
        .order_by(WorkflowRecord.created_at.desc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())

def update_workflow_status(
    db: Session,
    workflow_id: UUID,
    next_status: WorkflowStatus,
    error: str | None = None,
) -> WorkflowRecord:
    """Validate and persist a workflow status transition."""

    workflow_record = get_workflow(db, workflow_id)

    if workflow_record is None:
        raise WorkflowNotFoundError(
            f"Workflow '{workflow_id}' was not found."
        )

    domain_workflow = Workflow(
        workflow_id=workflow_record.workflow_id,
        conversation_id=workflow_record.conversation_id,
        status=WorkflowStatus(workflow_record.status),
        current_agent=workflow_record.current_agent,
        intent=workflow_record.intent,
        context=workflow_record.workflow_context,
        created_at=workflow_record.created_at,
        updated_at=workflow_record.updated_at,
        completed_at=workflow_record.completed_at,
        error=workflow_record.error,
    )

    transition_workflow(
        workflow=domain_workflow,
        next_status=next_status,
        error=error,
    )

    workflow_record.status = domain_workflow.status.value
    workflow_record.updated_at = domain_workflow.updated_at
    workflow_record.completed_at = domain_workflow.completed_at
    workflow_record.error = domain_workflow.error

    try:
        db.commit()
        db.refresh(workflow_record)

    except StaleDataError as exc:
        db.rollback()
        raise WorkflowConflictError(
            "Workflow was modified by another transaction. "
            "Retrieve the latest workflow state and retry if appropriate."
        ) from exc

    except Exception:
        db.rollback()
        raise

    return workflow_record