from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class OutboundMessage(BaseModel):
    channel: Literal["web", "whatsapp", "sms", "voice", "api"]

    conversation_id: UUID

    recipient_id: str = Field(min_length=1)

    content: str = Field(min_length=1)

    content_type: Literal["text", "image", "audio", "file", "structured"] = "text"

    metadata: dict[str, Any] = Field(default_factory=dict)

    @field_validator("recipient_id", "content")
    @classmethod
    def validate_non_empty_strings(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Recipient ID and content cannot be empty")

        return value