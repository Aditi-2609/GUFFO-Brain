
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models.conversation import Conversation
from app.db.models.customer import Customer
from app.schemas.conversation import ConversationCreate


class CustomerNotFoundError(Exception):
    """Raised when the specified customer does not exist."""


class ConversationNotFoundError(Exception):
    """Raised when a conversation does not exist."""


def create_conversation(
    db: Session,
    conversation_data: ConversationCreate,
) -> Conversation:
    if conversation_data.customer_id is not None:
        customer = db.get(Customer, conversation_data.customer_id)

        if customer is None:
            raise CustomerNotFoundError("Customer not found.")

    conversation = Conversation(
        customer_id=conversation_data.customer_id,
        channel=conversation_data.channel,
        subject=conversation_data.subject,
        conversation_metadata=conversation_data.conversation_metadata,
    )

    try:
        db.add(conversation)
        db.commit()
        db.refresh(conversation)
    except Exception:
        db.rollback()
        raise

    return conversation


def get_conversation(
    db: Session,
    conversation_id: UUID,
) -> Conversation | None:
    return db.get(Conversation, conversation_id)


def list_conversations(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    customer_id: UUID | None = None,
    channel: str | None = None,
    status: str | None = None,
) -> list[Conversation]:
    statement = select(Conversation)

    if customer_id is not None:
        statement = statement.where(Conversation.customer_id == customer_id)

    if channel is not None:
        statement = statement.where(Conversation.channel == channel)

    if status is not None:
        statement = statement.where(Conversation.status == status)

    statement = (
        statement
        .order_by(Conversation.created_at.desc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def update_conversation_status(
    db: Session,
    conversation_id: UUID,
    new_status: str,
) -> Conversation:
    conversation = db.get(Conversation, conversation_id)

    if conversation is None:
        raise ConversationNotFoundError("Conversation not found.")

    conversation.status = new_status

    try:
        db.commit()
        db.refresh(conversation)
    except Exception:
        db.rollback()
        raise

    return conversation
