from datetime import UTC, datetime
from typing import Any

from app.channels.contracts.inbound import InboundMessage


class InboundMessageNormalizer:
    @staticmethod
    def normalize(
        channel: str,
        payload: dict[str, Any],
    ) -> InboundMessage:
        if not isinstance(payload, dict):
            raise ValueError("Inbound payload must be a dictionary")

        content = payload.get("content")

        if not isinstance(content, str):
            raise ValueError("Inbound payload content must be a string")

        content = content.strip()

        if not content:
            raise ValueError("Inbound payload must contain non-empty string content")

        received_at = payload.get("received_at")

        if received_at is None:
            received_at = datetime.now(UTC)

        return InboundMessage(
            channel=channel,
            external_message_id=payload.get("message_id"),
            external_user_id=payload.get("user_id"),
            conversation_id=payload.get("conversation_id"),
            content=content,
            content_type=payload.get("content_type", "text"),
            metadata=payload.get("metadata", {}),
            received_at=received_at,
        )