import csv
import unittest
from graphlib import TopologicalSorter
from pathlib import Path


class BacklogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "backlog.csv"
        with path.open(newline="", encoding="utf-8") as source:
            reader = csv.DictReader(source)
            cls.fields = reader.fieldnames or []
            cls.rows = list(reader)

    def test_required_fields(self):
        required = {"id", "sprint", "epic", "priority", "low_hours", "estimate_hours",
                    "high_hours", "title", "acceptance_criteria"}
        self.assertTrue(self.rows, "Empty backlog")
        self.assertCountEqual(self.fields, required | {"depends_on"})
        for line, row in enumerate(self.rows, start=2):
            with self.subTest(line=line):
                self.assertNotIn(None, row, "Extra CSV values")
                self.assertNotIn(None, row.values(), "Missing CSV values")
                for field in required:
                    self.assertTrue(row[field].strip(), field)

    def test_unique_ids(self):
        ids = [row["id"].strip() for row in self.rows]
        self.assertCountEqual(ids, set(ids))

    def test_dependencies(self):
        ids = {row["id"].strip() for row in self.rows}
        graph = TopologicalSorter()
        for row in self.rows:
            ticket = row["id"].strip()
            value = row["depends_on"].strip()
            dependencies = [item.strip() for item in value.split(",")] if value else []
            for dependency in dependencies:
                self.assertIn(dependency, ids, f"{ticket}: unknown dependency {dependency!r}")
                self.assertNotEqual(ticket, dependency, f"{ticket} depends on itself")
            graph.add(ticket, *dependencies)
        graph.prepare()  # Raises CycleError with the offending path.

    def test_estimates(self):
        for row in self.rows:
            with self.subTest(ticket=row["id"]):
                low = int(row["low_hours"])
                estimate = int(row["estimate_hours"])
                high = int(row["high_hours"])
                self.assertLessEqual(0, low)
                self.assertLessEqual(low, estimate)
                self.assertLessEqual(estimate, high)
