from dataclasses import dataclass, field


class RegistrationError(Exception):
    """Raised when an event or registration request is invalid."""


@dataclass
class Event:
    """A campus event with its capacity and registered students."""

    event_id: int
    title: str
    capacity: int
    students: dict = field(default_factory=dict)

    @property
    def seats_left(self):
        """Return the number of free seats."""
        return self.capacity - len(self.students)
