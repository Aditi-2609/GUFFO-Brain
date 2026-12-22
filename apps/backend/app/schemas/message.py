
from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class MessageCreate(BaseModel):
    role: str = Field(
        min_length=1,
        max_length=32,
    )

    content: str = Field(
        min_length=1,
    )

    content_type: str = Field(
        default="text",
        min_length=1,
        max_length=32,
    )

    message_metadata: dict[str, Any] = Field(
        default_factory=dict,
    )


class MessageResponse(BaseModel):
    id: UUID
    conversation_id: UUID
    role: str
    content: str
    content_type: str
    message_metadata: dict[str, Any]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
