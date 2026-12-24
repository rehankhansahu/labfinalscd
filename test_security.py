import pytest

from models import RegistrationError
from service import EventService


@pytest.mark.parametrize("title", ["a" * 101, "bad\x1b[2J"])
def test_unsafe_text_rejected(title):
    with pytest.raises(RegistrationError):
        EventService().add_event(title, 5)
