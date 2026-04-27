"""Sample tests for database.py.

These tests use a temporary database file so they do not interfere
with the application's records.db. Extend this file as you implement
each CRUD helper.
"""
import os
import sqlite3
import tempfile
import unittest
from unittest import mock

import database


class InitDbTests(unittest.TestCase):
    """Verify init_db creates the records table."""

    def setUp(self) -> None:
        """Point database.DB_NAME at a fresh temp file for each test."""
        self.tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        self.tmp.close()
        self.patcher = mock.patch.object(
            database, "DB_NAME", self.tmp.name
        )
        self.patcher.start()

    def tearDown(self) -> None:
        """Remove the temp file and stop patching."""
        self.patcher.stop()
        os.unlink(self.tmp.name)

    def test_creates_records_table(self) -> None:
        """init_db should create a records table with an id column."""
        database.init_db()
        conn = sqlite3.connect(self.tmp.name)
        cursor = conn.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name='records'"
        )
        self.assertIsNotNone(cursor.fetchone())
        conn.close()


# TODO: add tests for add_record, get_all_records, get_record,
# update_record, and delete_record as you implement them.


if __name__ == "__main__":
    unittest.main()
