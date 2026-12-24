import pytest

from models import RegistrationError
from service import EventService


@pytest.fixture
def service():
    return EventService()


@pytest.fixture
def event(service):
    return service.add_event("Workshop", 2)


def test_add_and_list_event(service, event):
    assert service.list_events() == [event]


def test_successful_registration(service, event):
    service.register(event.event_id, "Ali")
    assert event.seats_left == 1


def test_duplicate_registration(service, event):
    service.register(event.event_id, "Ali")
    with pytest.raises(RegistrationError, match="already"):
        service.register(event.event_id, "  ALI ")


def test_invalid_event_id(service):
    with pytest.raises(RegistrationError, match="Invalid"):
        service.register(99, "Ali")


def test_capacity_limit(service, event):
    service.register(event.event_id, "Ali")
    service.register(event.event_id, "Sara")
    with pytest.raises(RegistrationError, match="full"):
        service.register(event.event_id, "Ahmed")


def test_cancellation(service, event):
    service.register(event.event_id, "Ali")
    service.cancel(event.event_id, "ali")
    assert event.seats_left == 2
