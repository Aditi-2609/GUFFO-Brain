
from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest

from app.schemas.conversation import ConversationCreate
from app.schemas.message import MessageCreate
from app.services.conversation_service import create_conversation
from app.services.message_service import (
    ConversationNotFoundError,
    create_message,
    get_message,
    list_messages,
)


def create_test_conversation(db_session):
    return create_conversation(
        db_session,
        ConversationCreate(channel="web"),
    )


def test_create_message(db_session):
    conversation = create_test_conversation(db_session)

    message_data = MessageCreate(
        role="customer",
        content="Hello, I need help with my order.",
    )

    message = create_message(db_session, conversation.id, message_data)

    assert message.id is not None
    assert message.conversation_id == conversation.id
    assert message.role == "customer"
    assert message.content == "Hello, I need help with my order."
    assert message.content_type == "text"


def test_create_message_with_metadata(db_session):
    conversation = create_test_conversation(db_session)

    message_data = MessageCreate(
        role="assistant",
        content="Your order is being processed.",
        message_metadata={"source": "support_agent"},
    )

    message = create_message(db_session, conversation.id, message_data)

    assert message.message_metadata == {"source": "support_agent"}


def test_create_message_with_invalid_conversation(db_session):
    message_data = MessageCreate(
        role="customer",
        content="Hello",
    )

    with pytest.raises(ConversationNotFoundError):
        create_message(db_session, uuid4(), message_data)


def test_get_message(db_session):
    conversation = create_test_conversation(db_session)

    message = create_message(
        db_session,
        conversation.id,
        MessageCreate(role="customer", content="Hello"),
    )

    result = get_message(db_session, message.id)

    assert result is not None
    assert result.id == message.id


def test_get_nonexistent_message(db_session):
    result = get_message(db_session, uuid4())

    assert result is None



def test_list_messages(db_session):
    conversation = create_test_conversation(db_session)

    first_message = create_message(
        db_session,
        conversation.id,
        MessageCreate(role="customer", content="First message"),
    )

    second_message = create_message(
        db_session,
        conversation.id,
        MessageCreate(role="assistant", content="Second message"),
    )

    base_time = datetime.now(UTC)

    first_message.created_at = base_time
    second_message.created_at = base_time + timedelta(seconds=1)
    db_session.commit()

    messages = list_messages(db_session, conversation.id)

    assert len(messages) == 2
    assert messages[0].content == "First message"
    assert messages[1].content == "Second message"


def test_filter_messages_by_conversation(db_session):
    conversation_one = create_test_conversation(db_session)
    conversation_two = create_test_conversation(db_session)

    create_message(
        db_session,
        conversation_one.id,
        MessageCreate(role="customer", content="Message one"),
    )

    create_message(
        db_session,
        conversation_two.id,
        MessageCreate(role="customer", content="Message two"),
    )

    messages = list_messages(db_session, conversation_one.id)

    assert len(messages) == 1
    assert messages[0].content == "Message one"



def test_list_messages_with_pagination(db_session):
    conversation = create_test_conversation(db_session)

    created_messages = []

    for number in range(3):
        message = create_message(
            db_session,
            conversation.id,
            MessageCreate(
                role="customer",
                content=f"Message {number + 1}",
            ),
        )
        created_messages.append(message)

    base_time = datetime.now(UTC)

    for number, message in enumerate(created_messages):
        message.created_at = base_time + timedelta(seconds=number)

    db_session.commit()

    messages = list_messages(
        db_session,
        conversation.id,
        skip=1,
        limit=1,
    )

    assert len(messages) == 1
    assert messages[0].content == "Message 2"
