
import asyncio
from datetime import UTC, datetime
from uuid import uuid4

import pytest

from app.channels.contracts.adapter import BaseChannelAdapter
from app.channels.contracts.inbound import InboundMessage
from app.channels.contracts.outbound import OutboundMessage


def test_base_channel_adapter_cannot_be_instantiated():
    with pytest.raises(TypeError):
        BaseChannelAdapter()


class MockChannelAdapter(BaseChannelAdapter):
    def __init__(self) -> None:
        super().__init__(channel="web")

    async def send(self, message: OutboundMessage) -> bool:
        return True

    async def receive(self, payload: dict) -> InboundMessage:
        return InboundMessage(
            channel="web",
            external_message_id=payload.get("message_id"),
            external_user_id=payload.get("user_id"),
            content=payload["content"],
            received_at=payload["received_at"],
        )

    async def health_check(self) -> bool:
        return True


def test_concrete_adapter_can_be_instantiated():
    adapter = MockChannelAdapter()

    assert isinstance(adapter, BaseChannelAdapter)


def test_concrete_adapter_implements_send():
    adapter = MockChannelAdapter()

    message = OutboundMessage(
        channel="web",
        conversation_id=uuid4(),
        recipient_id="user-001",
        content="Hello",
    )

    assert asyncio.run(adapter.send(message)) is True


def test_concrete_adapter_implements_health_check():
    adapter = MockChannelAdapter()

    assert asyncio.run(adapter.health_check()) is True


def test_concrete_adapter_normalizes_inbound_payload():
    adapter = MockChannelAdapter()

    payload = {
        "message_id": "msg-001",
        "user_id": "user-001",
        "content": "Hello GUFFO",
        "received_at": datetime.now(UTC),
    }

    message = asyncio.run(adapter.receive(payload))

    assert message.channel == "web"
    assert message.external_message_id == "msg-001"
    assert message.external_user_id == "user-001"
    assert message.content == "Hello GUFFO"


def test_adapter_normalizes_inbound_using_its_channel():
    adapter = MockChannelAdapter()

    payload = {
        "message_id": "msg-002",
        "user_id": "user-002",
        "content": "Track my order",
        "received_at": datetime.now(UTC),
    }

    message = adapter.normalize_inbound(payload)

    assert message.channel == "web"
    assert message.external_message_id == "msg-002"
    assert message.external_user_id == "user-002"
    assert message.content == "Track my order"
