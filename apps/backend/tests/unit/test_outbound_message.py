
from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.channels.contracts.outbound import OutboundMessage


def test_valid_outbound_message():
    message = OutboundMessage(
        channel="whatsapp",
        conversation_id=uuid4(),
        recipient_id="user-001",
        content="Your order has shipped.",
    )

    assert message.channel == "whatsapp"
    assert message.recipient_id == "user-001"
    assert message.content == "Your order has shipped."
    assert message.content_type == "text"


def test_outbound_message_accepts_all_channels():
    for channel in ("web", "whatsapp", "sms", "voice", "api"):
        message = OutboundMessage(
            channel=channel,
            conversation_id=uuid4(),
            recipient_id="user-001",
            content="Test message",
        )
        assert message.channel == channel


def test_outbound_message_rejects_invalid_channel():
    with pytest.raises(ValidationError):
        OutboundMessage(
            channel="telegram",
            conversation_id=uuid4(),
            recipient_id="user-001",
            content="Test message",
        )


def test_outbound_message_rejects_empty_recipient():
    with pytest.raises(ValidationError):
        OutboundMessage(
            channel="whatsapp",
            conversation_id=uuid4(),
            recipient_id="",
            content="Test message",
        )


def test_outbound_message_rejects_empty_content():
    with pytest.raises(ValidationError):
        OutboundMessage(
            channel="whatsapp",
            conversation_id=uuid4(),
            recipient_id="user-001",
            content="",
        )


def test_outbound_message_rejects_invalid_content_type():
    with pytest.raises(ValidationError):
        OutboundMessage(
            channel="whatsapp",
            conversation_id=uuid4(),
            recipient_id="user-001",
            content="Test message",
            content_type="video",
        )


def test_outbound_metadata_uses_independent_defaults():
    first = OutboundMessage(
        channel="web",
        conversation_id=uuid4(),
        recipient_id="user-001",
        content="First",
    )
    second = OutboundMessage(
        channel="web",
        conversation_id=uuid4(),
        recipient_id="user-002",
        content="Second",
    )

    first.metadata["source"] = "test"

    assert second.metadata == {}
