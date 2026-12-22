from app.channels.api.adapter import APIChannelAdapter
from app.channels.registry import ChannelRegistry
from app.channels.sms.adapter import SMSChannelAdapter
from app.channels.voice.adapter import VoiceChannelAdapter
from app.channels.web.adapter import WebChannelAdapter
from app.channels.whatsapp.adapter import WhatsAppChannelAdapter


def create_channel_registry() -> ChannelRegistry:
    registry = ChannelRegistry()

    registry.register("web", WebChannelAdapter())
    registry.register("whatsapp", WhatsAppChannelAdapter())
    registry.register("sms", SMSChannelAdapter())
    registry.register("voice", VoiceChannelAdapter())
    registry.register("api", APIChannelAdapter())

    return registry


channel_registry = create_channel_registry()