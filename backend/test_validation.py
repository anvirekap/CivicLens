import unittest
from pydantic import ValidationError
from main import IssueCreate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.report = dict(title="Pothole", description="Damaged road",
                           location="Ottawa", latitude=45.4, longitude=-75.7)

    def test_valid_report(self):
        self.assertEqual(IssueCreate(**self.report).title, "Pothole")

    def test_invalid_coordinates(self):
        for field, value in [("latitude", 91), ("longitude", -181)]:
            with self.subTest(field=field), self.assertRaises(ValidationError):
                IssueCreate(**{**self.report, field: value})

    def test_invalid_title(self):
        for title in ["", "x" * 201]:
            with self.subTest(title=title), self.assertRaises(ValidationError):
                IssueCreate(**{**self.report, "title": title})
