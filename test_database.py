import os
import tempfile
import unittest

import database


class QueueTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        database.DB_NAME = os.path.join(self.folder.name, "test.db")
        database.init_db()

    def tearDown(self):
        self.folder.cleanup()

    def test_tickets_are_called_in_order(self):
        first = database.add_ticket()
        second = database.add_ticket()

        self.assertEqual(database.call_next(), first)
        self.assertEqual(database.call_next(), second)

    def test_empty_queue_returns_none(self):
        self.assertIsNone(database.call_next())


if __name__ == "__main__":
    unittest.main()