import unittest
from contextlib import redirect_stdout
from io import StringIO

from cannasignal.demo import content_hash, main, version_diff


class DemoTests(unittest.TestCase):
    def test_demo_labels_synthetic_changes(self):
        output = StringIO()
        with redirect_stdout(output):
            main()
        text = output.getvalue()
        self.assertTrue(text.startswith("SYNTHETIC DEMO — NOT LAW: SYNTHETIC-001\n"))
        self.assertIn("-Section 2. Reports are due annually.", text)
        self.assertIn("+Section 2. Reports are due quarterly.", text)

    def test_hash_stable(self):
        self.assertEqual(content_hash("same"), content_hash("same"))
        self.assertNotEqual(content_hash("same"), content_hash("changed"))

    def test_diff(self):
        result = version_diff("annual", "quarterly")
        self.assertIn("-annual", result)
        self.assertIn("+quarterly", result)
        self.assertEqual(version_diff("same", "same"), "")
