from models import RegistrationError
from service import EventService

MENU = """
1. View events
2. Register
3. Cancel registration
4. Add event (admin)
5. Exit
"""


def read_number(prompt):
    """Ask for a whole number.

    Raises RegistrationError if the input is not a number.
    """
    try:
        return int(input(prompt).strip())
    except ValueError:
        raise RegistrationError("Please enter a whole number.") from None


def show_events(service):
    """Print every event with its free seats."""
    for event in service.list_events():
        print(f"{event.event_id}. {event.title} ({event.seats_left}/{event.capacity} seats left)")


def handle(choice, service):
    """Run one menu action and print the result."""
    if choice == "1":
        show_events(service)
    elif choice == "2":
        service.register(read_number("Event ID: "), input("Student name: "))
        print("Registration successful.")
    elif choice == "3":
        service.cancel(read_number("Event ID: "), input("Student name: "))
        print("Registration cancelled.")
    elif choice == "4":
        event = service.add_event(input("Title: "), read_number("Capacity: "))
        print(f"Event added with ID {event.event_id}.")
    else:
        print("Invalid choice.")


def main():
    """Start the menu loop with two sample events."""
    service = EventService()
    service.add_event("AI Workshop", 30)
    service.add_event("Coding Contest", 2)
    while True:
        print(MENU)
        try:
            choice = input("Choose: ").strip()
            if choice == "5":
                break
            handle(choice, service)
        except RegistrationError as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
