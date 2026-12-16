import unittest
from cannasignal.demo import content_hash, version_diff

class DemoTests(unittest.TestCase):
    def test_hash_stable(self):
        self.assertEqual(content_hash("same"), content_hash("same"))
        self.assertNotEqual(content_hash("same"), content_hash("changed"))

    def test_diff(self):
        result = version_diff("annual", "quarterly")
        self.assertIn("-annual", result)
        self.assertIn("+quarterly", result)
        self.assertEqual(version_diff("same", "same"), "")
