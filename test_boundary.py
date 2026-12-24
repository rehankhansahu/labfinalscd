import pytest

from models import RegistrationError
from service import EventService


@pytest.mark.parametrize("capacity", [0, -1, True, 2.5])
def test_bad_capacity_rejected(capacity):
    with pytest.raises(RegistrationError):
        EventService().add_event("Talk", capacity)


@pytest.mark.parametrize("name", ["", "   "])
def test_empty_name_rejected(name):
    service = EventService()
    event = service.add_event("Talk", 1)
    with pytest.raises(RegistrationError):
        service.register(event.event_id, name)


def test_cancelled_seat_can_be_reused():
    service = EventService()
    event = service.add_event("Talk", 1)
    service.register(event.event_id, "Ali")
    service.cancel(event.event_id, "Ali")
    service.register(event.event_id, "Sara")
    assert event.seats_left == 0
