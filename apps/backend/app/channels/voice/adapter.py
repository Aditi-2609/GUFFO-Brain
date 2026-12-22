
from typing import Any

from app.channels.contracts.adapter import BaseChannelAdapter
from app.channels.contracts.inbound import InboundMessage
from app.channels.contracts.outbound import OutboundMessage


class VoiceChannelAdapter(BaseChannelAdapter):
    def __init__(self) -> None:
        super().__init__(channel="voice")

    async def send(self, message: OutboundMessage) -> bool:
        if message.channel != self.channel:
            raise ValueError("Message channel does not match adapter channel")

        # Actual voice delivery will be handled by the telephony layer.
        return True

    async def receive(self, payload: dict[str, Any]) -> InboundMessage:
        normalized_payload = {
            "message_id": payload.get("message_id"),
            "user_id": payload.get("user_id"),
            "content": payload.get("content"),
            "content_type": payload.get("content_type", "audio"),
            "metadata": payload.get("metadata", {}),
            "received_at": payload.get("received_at"),
            "conversation_id": payload.get("conversation_id"),
        }

        return self.normalize_inbound(normalized_payload)

    async def health_check(self) -> bool:
        return True
