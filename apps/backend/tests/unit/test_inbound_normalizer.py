
from datetime import UTC, datetime
from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.channels.contracts.normalizer import InboundMessageNormalizer


def test_normalize_valid_payload():
    payload = {
        "message_id": "msg-001",
        "user_id": "user-001",
        "content": "Where is my order?",
        "received_at": datetime.now(UTC),
    }

    message = InboundMessageNormalizer.normalize("whatsapp", payload)

    assert message.channel == "whatsapp"
    assert message.external_message_id == "msg-001"
    assert message.external_user_id == "user-001"
    assert message.content == "Where is my order?"


def test_normalize_payload_with_optional_fields():
    conversation_id = uuid4()

    payload = {
        "content": "Hello",
        "conversation_id": conversation_id,
        "content_type": "text",
        "metadata": {"source": "test"},
    }

    message = InboundMessageNormalizer.normalize("web", payload)

    assert message.conversation_id == conversation_id
    assert message.metadata == {"source": "test"}
    assert message.content_type == "text"


def test_normalize_payload_generates_received_at():
    payload = {"content": "Hello"}

    message = InboundMessageNormalizer.normalize("web", payload)

    assert isinstance(message.received_at, datetime)
    assert message.received_at.tzinfo is not None


def test_normalize_payload_rejects_missing_content():
    with pytest.raises(ValueError):
        InboundMessageNormalizer.normalize("web", {})


def test_normalize_payload_rejects_empty_content():
    payload = {"content": "   "}

    with pytest.raises(ValueError):
        InboundMessageNormalizer.normalize("web", payload)


def test_normalize_payload_rejects_invalid_channel():
    payload = {"content": "Hello"}

    with pytest.raises(ValidationError):
        InboundMessageNormalizer.normalize("telegram", payload)


def test_normalize_payload_rejects_invalid_content_type():
    payload = {
        "content": "Hello",
        "content_type": "video",
    }

    with pytest.raises(ValidationError):
        InboundMessageNormalizer.normalize("web", payload)


def test_normalize_payload_uses_default_metadata():
    payload = {"content": "Hello"}

    message = InboundMessageNormalizer.normalize("web", payload)

    assert message.metadata == {}


def test_normalize_payload_rejects_naive_received_at():
    payload = {
        "content": "Hello",
        "received_at": datetime(2026, 12, 22, 10, 30),
    }

    with pytest.raises(ValidationError):
        InboundMessageNormalizer.normalize("web", payload)


def test_normalize_payload_rejects_invalid_metadata():
    payload = {
        "content": "Hello",
        "metadata": "invalid-metadata",
    }

    with pytest.raises(ValidationError):
        InboundMessageNormalizer.normalize("web", payload)

def test_normalize_payload_strips_content_whitespace():
    payload = {
        "content": "  Hello GUFFO-Brain  ",
    }

    message = InboundMessageNormalizer.normalize("web", payload)

    assert message.content == "Hello GUFFO-Brain"


def test_normalize_payload_rejects_non_string_content():
    payload = {
        "content": 12345,
    }

    with pytest.raises(ValueError):
        InboundMessageNormalizer.normalize("web", payload)