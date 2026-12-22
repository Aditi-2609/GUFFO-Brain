
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.conversation import (
    ConversationCreate,
    ConversationResponse,
    ConversationStatusUpdate,
)
from app.services.conversation_service import (
    ConversationNotFoundError,
    CustomerNotFoundError,
    create_conversation,
    get_conversation,
    list_conversations,
    update_conversation_status,
)

router = APIRouter()


@router.post(
    "/conversations",
    response_model=ConversationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_conversation_endpoint(
    conversation_data: ConversationCreate,
    db: Session = Depends(get_db),
) -> ConversationResponse:
    try:
        return create_conversation(db, conversation_data)
    except CustomerNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc


@router.get(
    "/conversations",
    response_model=list[ConversationResponse],
)
def list_conversations_endpoint(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    customer_id: UUID | None = None,
    channel: str | None = None,
    conversation_status: str | None = Query(default=None, alias="status"),
    db: Session = Depends(get_db),
) -> list[ConversationResponse]:
    return list_conversations(
        db,
        skip=skip,
        limit=limit,
        customer_id=customer_id,
        channel=channel,
        status=conversation_status,
    )


@router.get(
    "/conversations/{conversation_id}",
    response_model=ConversationResponse,
)
def get_conversation_endpoint(
    conversation_id: UUID,
    db: Session = Depends(get_db),
) -> ConversationResponse:
    conversation = get_conversation(db, conversation_id)

    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )

    return conversation


@router.patch(
    "/conversations/{conversation_id}/status",
    response_model=ConversationResponse,
)
def update_conversation_status_endpoint(
    conversation_id: UUID,
    status_data: ConversationStatusUpdate,
    db: Session = Depends(get_db),
) -> ConversationResponse:
    try:
        return update_conversation_status(
            db,
            conversation_id,
            status_data.status,
        )
    except ConversationNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc
