from models import Event, RegistrationError


def clean_text(value, label):
    """Return value without extra spaces.

    Raises RegistrationError if value is not text is empty, too long or unprintable.
    """
    if not isinstance(value, str) or not value.strip():
        raise RegistrationError(f"{label} cannot be empty.")
    text = " ".join(value.split())
    if len(text) > 100 or not text.isprintable():
        raise RegistrationError(f"{label} is too long or has invalid characters.")
    return text


class EventService:
    """Keeps events in memory and applies the registration rules."""

    def __init__(self):
        self._events = {}
        self._next_id = 1

    def add_event(self, title, capacity):
        """Create, store and return a new event.

        Raises RegistrationError for an empty title or a capacity below 1.
        """
        title = clean_text(title, "Event title")
        if type(capacity) is not int or capacity < 1:
            raise RegistrationError("Capacity must be a whole number above 0.")
        event = Event(self._next_id, title, capacity)
        self._events[event.event_id] = event
        self._next_id += 1
        return event

    def list_events(self):
        """Return all events in the order they were added."""
        return list(self._events.values())

    def get_event(self, event_id):
        """Return the event with event_id.

        Raises RegistrationError if it does not exist.
        """
        if event_id not in self._events:
            raise RegistrationError("Invalid event ID.")
        return self._events[event_id]

    def register(self, event_id, student_name):
        """Add a student to an event.

        Raises RegistrationError for an invalid ID, empty name,
        duplicate registration or full event.
        """
        event = self.get_event(event_id)
        name = clean_text(student_name, "Student name")
        key = name.casefold()
        if key in event.students:
            raise RegistrationError("Student is already registered.")
        if len(event.students) >= event.capacity:
            raise RegistrationError("Event is full.")
        event.students[key] = name

    def cancel(self, event_id, student_name):
        """Remove a student from an event.

        Raises RegistrationError if the ID or registration is not found.
        """
        event = self.get_event(event_id)
        key = clean_text(student_name, "Student name").casefold()
        if key not in event.students:
            raise RegistrationError("Registration not found.")
        del event.students[key]
