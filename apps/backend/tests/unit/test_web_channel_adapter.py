
import asyncio
from datetime import UTC, datetime
from uuid import uuid4

import pytest

from app.channels.contracts.adapter import BaseChannelAdapter
from app.channels.contracts.outbound import OutboundMessage
from app.channels.web.adapter import WebChannelAdapter


def test_web_adapter_can_be_instantiated():
    adapter = WebChannelAdapter()

    assert isinstance(adapter, BaseChannelAdapter)
    assert adapter.channel == "web"


def test_web_adapter_sends_valid_message():
    adapter = WebChannelAdapter()

    message = OutboundMessage(
        channel="web",
        conversation_id=uuid4(),
        recipient_id="user-001",
        content="Hello from GUFFO",
    )

    assert asyncio.run(adapter.send(message)) is True


def test_web_adapter_rejects_wrong_channel():
    adapter = WebChannelAdapter()

    message = OutboundMessage(
        channel="whatsapp",
        conversation_id=uuid4(),
        recipient_id="user-001",
        content="Hello",
    )

    with pytest.raises(ValueError):
        asyncio.run(adapter.send(message))


def test_web_adapter_receives_message():
    adapter = WebChannelAdapter()

    payload = {
        "message_id": "web-msg-001",
        "user_id": "web-user-001",
        "content": "I need help with my order",
        "received_at": datetime.now(UTC),
    }

    message = asyncio.run(adapter.receive(payload))

    assert message.channel == "web"
    assert message.external_message_id == "web-msg-001"
    assert message.external_user_id == "web-user-001"
    assert message.content == "I need help with my order"


def test_web_adapter_health_check():
    adapter = WebChannelAdapter()

    assert asyncio.run(adapter.health_check()) is True
