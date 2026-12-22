import pytest

from app.channels.contracts.adapter import BaseChannelAdapter
from app.channels.contracts.outbound import OutboundMessage
from app.channels.registry import ChannelRegistry


class MockWebAdapter(BaseChannelAdapter):
    def __init__(self) -> None:
        super().__init__(channel="web")

    async def send(self, message: OutboundMessage) -> bool:
        return True

    async def health_check(self) -> bool:
        return True


def test_register_adapter():
    registry = ChannelRegistry()
    adapter = MockWebAdapter()

    registry.register("web", adapter)

    assert registry.is_registered("web")


def test_get_registered_adapter():
    registry = ChannelRegistry()
    adapter = MockWebAdapter()

    registry.register("web", adapter)

    assert registry.get("web") is adapter


def test_duplicate_registration_raises_error():
    registry = ChannelRegistry()

    registry.register("web", MockWebAdapter())

    with pytest.raises(ValueError):
        registry.register("web", MockWebAdapter())


def test_get_unregistered_adapter_raises_error():
    registry = ChannelRegistry()

    with pytest.raises(KeyError):
        registry.get("whatsapp")


def test_list_registered_channels():
    registry = ChannelRegistry()

    registry.register("web", MockWebAdapter())

    assert registry.list_channels() == ["web"]


def test_registry_starts_empty():
    registry = ChannelRegistry()

    assert registry.list_channels() == []

def test_register_rejects_mismatched_adapter_channel():
    registry = ChannelRegistry()
    adapter = MockWebAdapter()

    with pytest.raises(ValueError, match="does not match"):
        registry.register("whatsapp", adapter)
