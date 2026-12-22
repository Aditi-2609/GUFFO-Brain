
from asyncio import run
from datetime import UTC, datetime
from uuid import uuid4

import pytest

from app.channels.api.adapter import APIChannelAdapter
from app.channels.contracts.outbound import OutboundMessage


def test_api_adapter_can_be_instantiated():
    adapter = APIChannelAdapter()

    assert adapter.channel == "api"


def test_api_adapter_sends_valid_message():
    adapter = APIChannelAdapter()

    message = OutboundMessage(
        channel="api",
        conversation_id=uuid4(),
        recipient_id="client-001",
        content="Test API message",
    )

    assert run(adapter.send(message)) is True


def test_api_adapter_rejects_wrong_channel():
    adapter = APIChannelAdapter()

    message = OutboundMessage(
        channel="web",
        conversation_id=uuid4(),
        recipient_id="client-001",
        content="Test API message",
    )

    with pytest.raises(ValueError, match="Message channel does not match"):
        run(adapter.send(message))


def test_api_adapter_receives_structured_message():
    adapter = APIChannelAdapter()

    payload = {
        "message_id": "msg-001",
        "user_id": "client-001",
        "content": '{"action": "get_status"}',
        "content_type": "structured",
        "metadata": {"source": "external_api"},
        "received_at": datetime.now(UTC),
    }

    result = run(adapter.receive(payload))

    assert result.channel == "api"
    assert result.external_message_id == "msg-001"
    assert result.external_user_id == "client-001"
    assert result.content_type == "structured"
    assert result.metadata["source"] == "external_api"


def test_api_adapter_defaults_to_structured_content():
    adapter = APIChannelAdapter()

    payload = {
        "content": '{"event": "created"}',
    }

    result = run(adapter.receive(payload))

    assert result.content_type == "structured"


def test_api_adapter_health_check():
    adapter = APIChannelAdapter()

    assert run(adapter.health_check()) is True
