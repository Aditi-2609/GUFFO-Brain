
import asyncio
from datetime import UTC, datetime
from uuid import uuid4

import pytest

from app.channels.contracts.adapter import BaseChannelAdapter
from app.channels.contracts.outbound import OutboundMessage
from app.channels.whatsapp.adapter import WhatsAppChannelAdapter


def test_whatsapp_adapter_can_be_instantiated():
    adapter = WhatsAppChannelAdapter()

    assert isinstance(adapter, BaseChannelAdapter)
    assert adapter.channel == "whatsapp"


def test_whatsapp_adapter_sends_valid_message():
    adapter = WhatsAppChannelAdapter()

    message = OutboundMessage(
        channel="whatsapp",
        conversation_id=uuid4(),
        recipient_id="919876543210",
        content="Your order has shipped.",
    )

    assert asyncio.run(adapter.send(message)) is True


def test_whatsapp_adapter_rejects_wrong_channel():
    adapter = WhatsAppChannelAdapter()

    message = OutboundMessage(
        channel="web",
        conversation_id=uuid4(),
        recipient_id="user-001",
        content="Hello",
    )

    with pytest.raises(ValueError):
        asyncio.run(adapter.send(message))


def test_whatsapp_adapter_receives_message():
    adapter = WhatsAppChannelAdapter()

    payload = {
        "message_id": "wa-msg-001",
        "user_id": "919876543210",
        "content": "Where is my order?",
        "received_at": datetime.now(UTC),
    }

    message = asyncio.run(adapter.receive(payload))

    assert message.channel == "whatsapp"
    assert message.external_message_id == "wa-msg-001"
    assert message.external_user_id == "919876543210"
    assert message.content == "Where is my order?"


def test_whatsapp_adapter_health_check():
    adapter = WhatsAppChannelAdapter()

    assert asyncio.run(adapter.health_check()) is True


def test_whatsapp_adapter_receives_image_message():
    adapter = WhatsAppChannelAdapter()

    payload = {
        "message_id": "wa-img-001",
        "user_id": "919876543210",
        "content": "https://example.com/image.jpg",
        "content_type": "image",
        "metadata": {"mime_type": "image/jpeg"},
        "received_at": datetime.now(UTC),
    }

    message = asyncio.run(adapter.receive(payload))

    assert message.content_type == "image"
    assert message.metadata["mime_type"] == "image/jpeg"
