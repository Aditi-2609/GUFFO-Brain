
from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ConversationBase(BaseModel):
    customer_id: UUID | None = None

    channel: str = Field(
        min_length=1,
        max_length=32,
    )

    subject: str | None = Field(
        default=None,
        max_length=255,
    )

    conversation_metadata: dict[str, Any] = Field(
        default_factory=dict,
    )


class ConversationCreate(ConversationBase):
    pass


class ConversationStatusUpdate(BaseModel):
    status: str = Field(
        min_length=1,
        max_length=32,
    )


class ConversationResponse(ConversationBase):
    id: UUID
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
