from datetime import datetime, timezone
from uuid import UUID, uuid4

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ticket import Ticket, TicketPriority, TicketStatus
from app.schemas.ticket_schema import TicketCreate, TicketUpdate


class TicketService:

    async def create_ticket(
        self,
        session: AsyncSession,
        ticket_data: TicketCreate
    ) -> Ticket:
        new_ticket = Ticket(
            id=uuid4(),
            title=ticket_data.title,
            description=ticket_data.description,
            priority=ticket_data.priority,
            status=TicketStatus.OPEN,
            assigned_to=ticket_data.assigned_to,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
        )

        session.add(new_ticket)
        await session.commit()
        await session.refresh(new_ticket)
        return new_ticket

    async def get_all_tickets(
        self,
        session: AsyncSession,
        ticket_status: TicketStatus | None = None,
        priority: TicketPriority | None = None
    ) -> list[Ticket]:
        query = select(Ticket)

        if ticket_status is not None:
            query = query.where(Ticket.status == ticket_status)

        if priority is not None:
            query = query.where(Ticket.priority == priority)

        query = query.order_by(Ticket.created_at.desc())

        result = await session.execute(query)
        return list(result.scalars().all())

    async def get_ticket_by_id(
        self,
        session: AsyncSession,
        ticket_id: UUID
    ) -> Ticket | None:
        return await session.get(Ticket, ticket_id)

    async def update_ticket(
        self,
        session: AsyncSession,
        ticket_id: UUID,
        ticket_data: TicketUpdate
    ) -> Ticket | None:
        existing_ticket = await session.get(Ticket, ticket_id)

        if existing_ticket is None:
            return None

        update_values = ticket_data.model_dump(exclude_unset=True)

        for field_name, field_value in update_values.items():
            setattr(existing_ticket, field_name, field_value)

        existing_ticket.updated_at = datetime.now(timezone.utc)

        await session.commit()
        await session.refresh(existing_ticket)
        return existing_ticket

    async def delete_ticket(
        self,
        session: AsyncSession,
        ticket_id: UUID
    ) -> bool:
        existing_ticket = await session.get(Ticket, ticket_id)

        if existing_ticket is None:
            return False

        await session.delete(existing_ticket)
        await session.commit()
        return True


# One shared service object
ticket_service = TicketService()