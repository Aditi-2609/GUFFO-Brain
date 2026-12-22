from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class InboundMessage(BaseModel):
    channel: Literal["web", "whatsapp", "sms", "voice", "api"]

    external_message_id: str | None = None
    external_user_id: str | None = None

    conversation_id: UUID | None = None

    content: str = Field(min_length=1)

    content_type: Literal["text", "image", "audio", "file", "structured"] = "text"

    metadata: dict[str, Any] = Field(default_factory=dict)

    received_at: datetime

    @field_validator("external_message_id", "external_user_id")
    @classmethod
    def validate_external_identifiers(cls, value: str | None) -> str | None:
        if value is not None:
            value = value.strip()

            if not value:
                raise ValueError("External identifiers cannot be empty")

        return value

    @field_validator("received_at")
    @classmethod
    def validate_received_at_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("received_at must be timezone-aware")

        return value