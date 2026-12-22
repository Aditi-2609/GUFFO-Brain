
from datetime import UTC, datetime
from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.channels.contracts.inbound import InboundMessage


def test_create_valid_inbound_message():
    message = InboundMessage(
        channel="whatsapp",
        external_message_id="msg-001",
        external_user_id="user-001",
        content="Where is my order?",
        received_at=datetime.now(UTC),
    )

    assert message.channel == "whatsapp"
    assert message.content == "Where is my order?"
    assert message.content_type == "text"
    assert message.conversation_id is None


def test_create_inbound_message_with_conversation_id():
    conversation_id = uuid4()

    message = InboundMessage(
        channel="web",
        conversation_id=conversation_id,
        content="Hello",
        received_at=datetime.now(UTC),
    )

    assert message.conversation_id == conversation_id


def test_inbound_message_rejects_invalid_channel():
    with pytest.raises(ValidationError):
        InboundMessage(
            channel="telegram",
            content="Hello",
            received_at=datetime.now(UTC),
        )


def test_inbound_message_rejects_invalid_content_type():
    with pytest.raises(ValidationError):
        InboundMessage(
            channel="web",
            content="Hello",
            content_type="video",
            received_at=datetime.now(UTC),
        )


def test_inbound_message_rejects_empty_content():
    with pytest.raises(ValidationError):
        InboundMessage(
            channel="web",
            content="",
            received_at=datetime.now(UTC),
        )


def test_inbound_message_metadata_uses_independent_defaults():
    first_message = InboundMessage(
        channel="web",
        content="First message",
        received_at=datetime.now(UTC),
    )

    second_message = InboundMessage(
        channel="web",
        content="Second message",
        received_at=datetime.now(UTC),
    )

    first_message.metadata["source"] = "website"

    assert second_message.metadata == {}

def test_inbound_message_strips_external_identifier_whitespace():
    message = InboundMessage(
        channel="web",
        external_message_id="  msg-001  ",
        external_user_id="  user-001  ",
        content="Hello",
        received_at=datetime.now(UTC),
    )

    assert message.external_message_id == "msg-001"
    assert message.external_user_id == "user-001"


def test_inbound_message_rejects_empty_external_message_id():
    with pytest.raises(ValidationError):
        InboundMessage(
            channel="web",
            external_message_id="   ",
            content="Hello",
            received_at=datetime.now(UTC),
        )


def test_inbound_message_rejects_empty_external_user_id():
    with pytest.raises(ValidationError):
        InboundMessage(
            channel="web",
            external_user_id="   ",
            content="Hello",
            received_at=datetime.now(UTC),
        )