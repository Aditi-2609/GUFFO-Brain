
import asyncio
from datetime import UTC, datetime
from uuid import uuid4

import pytest

from app.channels.contracts.adapter import BaseChannelAdapter
from app.channels.contracts.outbound import OutboundMessage
from app.channels.voice.adapter import VoiceChannelAdapter


def test_voice_adapter_can_be_instantiated():
    adapter = VoiceChannelAdapter()

    assert isinstance(adapter, BaseChannelAdapter)
    assert adapter.channel == "voice"


def test_voice_adapter_sends_valid_message():
    adapter = VoiceChannelAdapter()

    message = OutboundMessage(
        channel="voice",
        conversation_id=uuid4(),
        recipient_id="call-001",
        content="Your order has shipped.",
        content_type="audio",
    )

    assert asyncio.run(adapter.send(message)) is True


def test_voice_adapter_rejects_wrong_channel():
    adapter = VoiceChannelAdapter()

    message = OutboundMessage(
        channel="web",
        conversation_id=uuid4(),
        recipient_id="user-001",
        content="Hello",
    )

    with pytest.raises(ValueError):
        asyncio.run(adapter.send(message))


def test_voice_adapter_receives_audio_message():
    adapter = VoiceChannelAdapter()

    payload = {
        "message_id": "voice-msg-001",
        "user_id": "caller-001",
        "content": "audio-recording-reference",
        "content_type": "audio",
        "metadata": {"codec": "audio/wav"},
        "received_at": datetime.now(UTC),
    }

    message = asyncio.run(adapter.receive(payload))

    assert message.channel == "voice"
    assert message.content_type == "audio"
    assert message.metadata["codec"] == "audio/wav"


def test_voice_adapter_receives_transcription_text():
    adapter = VoiceChannelAdapter()

    payload = {
        "message_id": "voice-msg-002",
        "user_id": "caller-001",
        "content": "Where is my order?",
        "content_type": "text",
        "metadata": {"transcription": True},
        "received_at": datetime.now(UTC),
    }

    message = asyncio.run(adapter.receive(payload))

    assert message.content == "Where is my order?"
    assert message.content_type == "text"
    assert message.metadata["transcription"] is True


def test_voice_adapter_health_check():
    adapter = VoiceChannelAdapter()

    assert asyncio.run(adapter.health_check()) is True
