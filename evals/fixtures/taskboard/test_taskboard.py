import unittest

from taskboard import select, titles


class TaskboardTest(unittest.TestCase):
    def test_filter_then_limit(self):
        rows = [{'title': 'A', 'status': 'open'}, {'title': 'B', 'status': 'done'}]
        self.assertEqual(titles(select(rows, status='done', limit=1)), 'B')
