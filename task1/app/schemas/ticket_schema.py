from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models.ticket import TicketPriority, TicketStatus


class TicketCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=3,
        max_length=100,
        examples=["Login broken"]
    )

    description: str | None = Field(
        default=None,
        max_length=500,
        examples=["Users are unable to log in"]
    )

    priority: TicketPriority = Field(
        default=TicketPriority.MEDIUM,
        examples=["high"]
    )

    assigned_to: str | None = Field(
        default=None,
        max_length=100,
        examples=["Raghul"]
    )

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Title cannot be blank.")

        return value


class TicketUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=3,
        max_length=100
    )

    description: str | None = Field(
        default=None,
        max_length=500
    )

    priority: TicketPriority | None = None
    status: TicketStatus | None = None
    assigned_to: str | None = Field(default=None, max_length=100)

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str | None) -> str | None:
        if value is None:
            return value

        value = value.strip()

        if not value:
            raise ValueError("Title cannot be blank.")

        return value


class TicketResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str
    description: str | None
    priority: TicketPriority
    status: TicketStatus
    assigned_to: str | None
    created_at: datetime
    updated_at: datetime


class DeleteTicketResponse(BaseModel):
    message: str
    ticket_id: UUID