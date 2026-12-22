
from app.channels.contracts.adapter import BaseChannelAdapter
from app.channels.contracts.inbound import InboundMessage
from app.channels.contracts.outbound import OutboundMessage


class WebChannelAdapter(BaseChannelAdapter):
    def __init__(self) -> None:
        super().__init__(channel="web")

    async def send(self, message: OutboundMessage) -> bool:
        if message.channel != self.channel:
            raise ValueError("Message channel does not match adapter channel")

        # Web delivery will be handled by the WebSocket/API layer.
        return True

    async def receive(self, payload: dict) -> InboundMessage:
        return self.normalize_inbound(payload)

    async def health_check(self) -> bool:
        return True
