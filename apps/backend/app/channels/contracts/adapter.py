
from abc import ABC, abstractmethod
from typing import Any

from app.channels.contracts.inbound import InboundMessage
from app.channels.contracts.normalizer import InboundMessageNormalizer
from app.channels.contracts.outbound import OutboundMessage


class BaseChannelAdapter(ABC):
    def __init__(self, channel: str) -> None:
        self.channel = channel

    @abstractmethod
    async def send(self, message: OutboundMessage) -> bool:
        """Send an outbound message through the channel."""
        raise NotImplementedError

    def normalize_inbound(self, payload: dict[str, Any]) -> InboundMessage:
        """Normalize an incoming provider payload."""
        return InboundMessageNormalizer.normalize(
            channel=self.channel,
            payload=payload,
        )

    @abstractmethod
    async def health_check(self) -> bool:
        """Check whether the channel provider is available."""
        raise NotImplementedError
