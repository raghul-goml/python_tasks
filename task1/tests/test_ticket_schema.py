from app.schemas.ticket_schema import TicketCreate, TicketUpdate
import pytest
from pydantic import ValidationError

from app.models.ticket import TicketPriority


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


def test_ticket_create_trims_title():
    ticket = TicketCreate(title="  Login broken  ", priority="high")

    assert ticket.title == "Login broken"


def test_ticket_update_rejects_blank_title():
    with pytest.raises(ValidationError):
        TicketUpdate(title="   ")


def test_ticket_update_accepts_assigned_to():
    ticket = TicketUpdate(assigned_to="Raghul")

    assert ticket.assigned_to == "Raghul"
