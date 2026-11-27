import unittest

from todo import add_task


class TodoTests(unittest.TestCase):
    def test_add_task(self):
        tasks = []
        add_task(tasks, "Read the guide")
        self.assertEqual(tasks, ["Read the guide"])
