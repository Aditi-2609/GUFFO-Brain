
from app.channels.contracts.adapter import BaseChannelAdapter


class ChannelRegistry:
    def __init__(self) -> None:
        self._adapters: dict[str, BaseChannelAdapter] = {}

    def register(
        self,
        channel: str,
        adapter: BaseChannelAdapter,
    ) -> None:
        if channel != adapter.channel:
            raise ValueError(
                f"Registered channel '{channel}' does not match "
                f"adapter channel '{adapter.channel}'"
            )

        if channel in self._adapters:
            raise ValueError(f"Adapter already registered for channel: {channel}")

        self._adapters[channel] = adapter

    def get(self, channel: str) -> BaseChannelAdapter:
        adapter = self._adapters.get(channel)

        if adapter is None:
            raise KeyError(f"No adapter registered for channel: {channel}")

        return adapter

    def is_registered(self, channel: str) -> bool:
        return channel in self._adapters

    def list_channels(self) -> list[str]:
        return list(self._adapters.keys())
