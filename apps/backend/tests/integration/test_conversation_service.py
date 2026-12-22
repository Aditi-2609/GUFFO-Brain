
from uuid import uuid4

import pytest

from app.db.models.customer import Customer
from app.schemas.conversation import ConversationCreate
from app.services.conversation_service import (
    CustomerNotFoundError,
    create_conversation,
    get_conversation,
    list_conversations,
    update_conversation_status,
)


def test_create_conversation(db_session):
    conversation_data = ConversationCreate(
        channel="web",
        subject="Order enquiry",
    )

    conversation = create_conversation(db_session, conversation_data)

    assert conversation.id is not None
    assert conversation.channel == "web"
    assert conversation.status == "active"
    assert conversation.subject == "Order enquiry"


def test_create_conversation_with_customer(db_session):
    customer = Customer(name="Test Customer")
    db_session.add(customer)
    db_session.commit()
    db_session.refresh(customer)

    conversation_data = ConversationCreate(
        customer_id=customer.id,
        channel="whatsapp",
    )

    conversation = create_conversation(db_session, conversation_data)

    assert conversation.customer_id == customer.id


def test_create_conversation_with_invalid_customer(db_session):
    conversation_data = ConversationCreate(
        customer_id=uuid4(),
        channel="web",
    )

    with pytest.raises(CustomerNotFoundError):
        create_conversation(db_session, conversation_data)


def test_get_conversation(db_session):
    conversation = create_conversation(
        db_session,
        ConversationCreate(channel="web"),
    )

    result = get_conversation(db_session, conversation.id)

    assert result is not None
    assert result.id == conversation.id


def test_get_nonexistent_conversation(db_session):
    result = get_conversation(db_session, uuid4())

    assert result is None


def test_list_conversations(db_session):
    create_conversation(db_session, ConversationCreate(channel="web"))
    create_conversation(db_session, ConversationCreate(channel="whatsapp"))

    conversations = list_conversations(db_session)

    assert len(conversations) == 2


def test_filter_conversations_by_channel(db_session):
    create_conversation(db_session, ConversationCreate(channel="web"))
    create_conversation(db_session, ConversationCreate(channel="whatsapp"))

    conversations = list_conversations(db_session, channel="web")

    assert len(conversations) == 1
    assert conversations[0].channel == "web"


def test_update_conversation_status(db_session):
    conversation = create_conversation(
        db_session,
        ConversationCreate(channel="web"),
    )

    updated = update_conversation_status(
        db_session,
        conversation.id,
        "waiting",
    )

    assert updated.status == "waiting"
