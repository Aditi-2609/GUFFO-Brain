from app.channels.api.adapter import APIChannelAdapter
from app.channels.setup import create_channel_registry
from app.channels.sms.adapter import SMSChannelAdapter
from app.channels.voice.adapter import VoiceChannelAdapter
from app.channels.web.adapter import WebChannelAdapter
from app.channels.whatsapp.adapter import WhatsAppChannelAdapter


def test_create_channel_registry_registers_all_channels():
    registry = create_channel_registry()

    assert registry.list_channels() == [
        "web",
        "whatsapp",
        "sms",
        "voice",
        "api",
    ]


def test_web_adapter_is_registered():
    assert isinstance(create_channel_registry().get("web"), WebChannelAdapter)


def test_whatsapp_adapter_is_registered():
    assert isinstance(
        create_channel_registry().get("whatsapp"),
        WhatsAppChannelAdapter,
    )


def test_sms_adapter_is_registered():
    assert isinstance(create_channel_registry().get("sms"), SMSChannelAdapter)


def test_voice_adapter_is_registered():
    assert isinstance(create_channel_registry().get("voice"), VoiceChannelAdapter)


def test_api_adapter_is_registered():
    assert isinstance(create_channel_registry().get("api"), APIChannelAdapter)