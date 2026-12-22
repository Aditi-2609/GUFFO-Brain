
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models.conversation import Conversation
from app.db.models.message import Message
from app.schemas.message import MessageCreate


class ConversationNotFoundError(Exception):
    """Raised when the requested conversation does not exist."""


class MessageNotFoundError(Exception):
    """Raised when the requested message does not exist."""


def create_message(
    db: Session,
    conversation_id: UUID,
    message_data: MessageCreate,
) -> Message:
    conversation = db.get(Conversation, conversation_id)

    if conversation is None:
        raise ConversationNotFoundError(
            f"Conversation with ID {conversation_id} not found."
        )

    message = Message(
        conversation_id=conversation_id,
        role=message_data.role,
        content=message_data.content,
        content_type=message_data.content_type,
        message_metadata=message_data.message_metadata,
    )

    try:
        db.add(message)
        db.commit()
        db.refresh(message)
    except Exception:
        db.rollback()
        raise

    return message


def get_message(
    db: Session,
    message_id: UUID,
) -> Message | None:
    return db.get(Message, message_id)


def list_messages(
    db: Session,
    conversation_id: UUID,
    skip: int = 0,
    limit: int = 50,
) -> list[Message]:
    statement = (
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .order_by(Message.created_at.asc(), Message.id.asc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())
