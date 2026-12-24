import unittest

from classifier import classify_issue


class ClassifierTests(unittest.TestCase):
    def test_pothole(self):
        self.assertEqual(classify_issue("Pothole", "Damaged road"),
                         {"category": "Infrastructure", "priority": "Medium"})

    def test_unsafe_streetlight(self):
        self.assertEqual(classify_issue("Streetlight", "Unsafe at night"),
                         {"category": "Public Safety", "priority": "High"})

    def test_litter(self):
        self.assertEqual(classify_issue("Litter", "Trash in park"),
                         {"category": "Sanitation", "priority": "Low"})

    def test_unknown_issue(self):
        self.assertEqual(classify_issue("Other", "Needs review"),
                         {"category": "General", "priority": "Low"})


    def test_partial_word_does_not_match(self):
        self.assertEqual(classify_issue("Carpet", "Needs review"),
                         {"category": "General", "priority": "Low"})


if __name__ == "__main__":
    unittest.main()
