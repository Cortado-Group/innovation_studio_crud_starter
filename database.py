import logging
import sqlite3

logger = logging.getLogger(__name__)

DB_NAME = "records.db"


def init_db() -> None:
    """Create the database and default table if needed.

    Opens a SQLite connection, ensures the records table exists,
    commits the changes, and closes the connection.

    Args:
        None

    Returns:
        None

    Raises:
        sqlite3.Error: If the table cannot be created or written to.

    Examples:
        >>> init_db()
        # Logs indicate whether the table was created
    """
    logger.info("Initializing database")
    conn = sqlite3.connect(DB_NAME)
    # TODO: design a schema appropriate for your chosen domain.
    # The id column should remain an INTEGER PRIMARY KEY.
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()
    logger.info("Database setup complete")


def add_record(name: str) -> None:
    """Insert a new record into the database.

    Args:
        name (str): The name of the record to add.

    Returns:
        None

    Raises:
        sqlite3.Error: If the insert statement fails.

    Examples:
        >>> add_record("First entry")
    """
    # TODO: open a connection, execute a parameterized INSERT
    # statement, commit, and close the connection. Use ? placeholders
    # to avoid SQL injection.
    raise NotImplementedError("add_record is not yet implemented")


def get_all_records() -> list[tuple]:
    """Return every record in the database.

    Args:
        None

    Returns:
        list[tuple]: One tuple per row in the records table.

    Raises:
        sqlite3.Error: If the select statement fails.

    Examples:
        >>> get_all_records()
        [(1, 'First entry')]
    """
    # TODO: SELECT every row from the records table and return it.
    raise NotImplementedError("get_all_records is not yet implemented")


def get_record(record_id: int) -> tuple | None:
    """Return a single record by id, or None if it does not exist.

    Args:
        record_id (int): The primary key of the record to fetch.

    Returns:
        tuple | None: The matching row, or None if no row matched.

    Raises:
        sqlite3.Error: If the select statement fails.

    Examples:
        >>> get_record(1)
        (1, 'First entry')
    """
    # TODO: SELECT the row where id matches and return fetchone().
    raise NotImplementedError("get_record is not yet implemented")


def update_record(record_id: int, name: str) -> None:
    """Update an existing record.

    Args:
        record_id (int): The primary key of the record to update.
        name (str): The new value for the name column.

    Returns:
        None

    Raises:
        sqlite3.Error: If the update statement fails.

    Examples:
        >>> update_record(1, "Renamed entry")
    """
    # TODO: UPDATE the row where id matches. Remember the WHERE
    # clause — without it you will overwrite every row in the table.
    raise NotImplementedError("update_record is not yet implemented")


def delete_record(record_id: int) -> None:
    """Delete a record by id.

    Args:
        record_id (int): The primary key of the record to delete.

    Returns:
        None

    Raises:
        sqlite3.Error: If the delete statement fails.

    Examples:
        >>> delete_record(1)
    """
    # TODO: DELETE the row where id matches.
    raise NotImplementedError("delete_record is not yet implemented")
