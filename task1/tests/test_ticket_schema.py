import pytest
from pydantic import ValidationError

from app.models.ticket import TicketPriority
from app.schemas.ticket_schema import TicketCreate, TicketUpdate


@pytest.mark.parametrize("bad_title", [
    "",          
    "ab",        
    "a" * 101,   
])
def test_ticket_create_rejects_invalid_title(bad_title):
    with pytest.raises(ValidationError):
        TicketCreate(title=bad_title, priority=TicketPriority.MEDIUM)


def test_ticket_create_accepts_assigned_to():
    ticket = TicketCreate(
        title="Login broken",
        description="Users are unable to log in",
        priority=TicketPriority.HIGH,
        assigned_to="Raghul",
    )

    assert ticket.assigned_to == "Raghul"


def test_ticket_update_accepts_assigned_to():
    ticket = TicketUpdate(assigned_to="Raghul")

    assert ticket.assigned_to == "Raghul"
