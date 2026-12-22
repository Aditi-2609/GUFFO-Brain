
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.message import MessageCreate, MessageResponse
from app.services.message_service import (
    ConversationNotFoundError,
    create_message,
    get_message,
    list_messages,
)

router = APIRouter()


@router.post(
    "/conversations/{conversation_id}/messages",
    response_model=MessageResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_conversation_message(
    conversation_id: UUID,
    message_data: MessageCreate,
    db: Session = Depends(get_db),
):
    try:
        return create_message(db, conversation_id, message_data)
    except ConversationNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc


@router.get(
    "/conversations/{conversation_id}/messages",
    response_model=list[MessageResponse],
)
def read_conversation_messages(
    conversation_id: UUID,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db),
):
    from app.db.models.conversation import Conversation

    conversation = db.get(Conversation, conversation_id)

    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )

    return list_messages(
        db=db,
        conversation_id=conversation_id,
        skip=skip,
        limit=limit,
    )


@router.get(
    "/messages/{message_id}",
    response_model=MessageResponse,
)
def read_message(
    message_id: UUID,
    db: Session = Depends(get_db),
):
    message = get_message(db, message_id)

    if message is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Message not found.",
        )

    return message
