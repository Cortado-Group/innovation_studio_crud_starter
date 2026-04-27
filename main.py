import logging
import sys

from database import (
    init_db,
    add_record,
    get_all_records,
    get_record,
    update_record,
    delete_record,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


def display_menu() -> None:
    """Print the main menu options to the terminal.

    Args:
        None

    Returns:
        None

    Raises:
        None

    Examples:
        >>> display_menu()
        # Menu prints to stdout
    """
    print("\n--- CLI CRUD Starter ---")
    print("1. Add a new record")
    print("2. View all records")
    print("3. Update a record")
    print("4. Delete a record")
    print("5. Exit")
    print("------------------------")


def main() -> None:
    """Launch the CLI application and run the menu loop.

    Sets up logging, initializes the SQLite database, then loops
    until the user chooses to exit. Each menu branch is a TODO for
    you to implement using the helpers in database.py.

    Args:
        None

    Returns:
        None

    Raises:
        sqlite3.Error: If the database cannot be created or accessed.

    Examples:
        >>> main()
        # Interactive CLI begins
    """
    logger.info("Starting CLI application")
    init_db()
    logger.info("Database initialized")

    while True:
        display_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            # TODO: prompt the user for a record's fields and call
            # add_record(...). Confirm success to the user.
            print("Add: not yet implemented.")

        elif choice == "2":
            # TODO: call get_all_records() and print each row in a
            # readable format. Handle the empty case.
            print("View: not yet implemented.")

        elif choice == "3":
            # TODO: ask for an id, fetch the existing record with
            # get_record(...), prompt for new values (consider how
            # to let the user keep existing values), then call
            # update_record(...).
            print("Update: not yet implemented.")

        elif choice == "4":
            # TODO: ask for an id, confirm the deletion, then call
            # delete_record(...).
            print("Delete: not yet implemented.")

        elif choice == "5":
            print("Goodbye.")
            sys.exit(0)

        else:
            print("Invalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()
