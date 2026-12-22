
import asyncio
from datetime import UTC, datetime
from uuid import uuid4

import pytest

from app.channels.contracts.adapter import BaseChannelAdapter
from app.channels.contracts.outbound import OutboundMessage
from app.channels.sms.adapter import SMSChannelAdapter


def test_sms_adapter_can_be_instantiated():
    adapter = SMSChannelAdapter()

    assert isinstance(adapter, BaseChannelAdapter)
    assert adapter.channel == "sms"


def test_sms_adapter_sends_valid_message():
    adapter = SMSChannelAdapter()

    message = OutboundMessage(
        channel="sms",
        conversation_id=uuid4(),
        recipient_id="+919876543210",
        content="Your order has shipped.",
    )

    assert asyncio.run(adapter.send(message)) is True


def test_sms_adapter_rejects_wrong_channel():
    adapter = SMSChannelAdapter()

    message = OutboundMessage(
        channel="whatsapp",
        conversation_id=uuid4(),
        recipient_id="+919876543210",
        content="Hello",
    )

    with pytest.raises(ValueError):
        asyncio.run(adapter.send(message))


def test_sms_adapter_receives_message():
    adapter = SMSChannelAdapter()

    payload = {
        "message_id": "sms-msg-001",
        "user_id": "+919876543210",
        "content": "Track my order",
        "received_at": datetime.now(UTC),
    }

    message = asyncio.run(adapter.receive(payload))

    assert message.channel == "sms"
    assert message.external_message_id == "sms-msg-001"
    assert message.external_user_id == "+919876543210"
    assert message.content == "Track my order"


def test_sms_adapter_health_check():
    adapter = SMSChannelAdapter()

    assert asyncio.run(adapter.health_check()) is True


def test_sms_adapter_receives_message_with_metadata():
    adapter = SMSChannelAdapter()

    payload = {
        "message_id": "sms-msg-002",
        "user_id": "+919876543210",
        "content": "YES",
        "metadata": {
            "provider": "twilio",
            "status": "received",
        },
        "received_at": datetime.now(UTC),
    }

    message = asyncio.run(adapter.receive(payload))

    assert message.metadata["provider"] == "twilio"
    assert message.metadata["status"] == "received"
