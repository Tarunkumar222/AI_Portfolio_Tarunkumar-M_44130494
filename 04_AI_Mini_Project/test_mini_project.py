import unittest
from mini_project import build_model, classify_query

class StudyQueryClassifierTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = build_model()

    def test_programming_query_returns_valid_category(self):
        result = classify_query(self.model, "How do I debug a Java program?")
        self.assertIn(result, {"Programming", "Electronics", "Career"})

    def test_electronics_query_returns_valid_category(self):
        result = classify_query(self.model, "Explain an accelerometer sensor")
        self.assertIn(result, {"Programming", "Electronics", "Career"})

    def test_career_query_returns_valid_category(self):
        result = classify_query(self.model, "How do I prepare for placements?")
        self.assertIn(result, {"Programming", "Electronics", "Career"})

    def test_empty_query_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_query(self.model, "   ")

    def test_non_string_query_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_query(self.model, None)

if __name__ == "__main__":
    unittest.main()
