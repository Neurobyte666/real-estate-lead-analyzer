import unittest

from backend.analyzer import analyze_lead


class TestAnalyzer(unittest.TestCase):

    def test_complete_lead(self):
        text = (
            "I am looking for an apartment in Mannheim. "
            "My budget is €350,000 and I would like "
            "to buy within 3 months."
        )

        result = analyze_lead(text)

        self.assertEqual(result["location"], "Mannheim")
        self.assertEqual(result["budget"], 350000)
        self.assertEqual(result["timeline_months"], 3)
        self.assertEqual(result["score"], 100)
        self.assertEqual(result["missing_information"], [])

    def test_missing_timeline(self):
        text = "I am looking in Berlin. My budget is €250,000."

        result = analyze_lead(text)

        self.assertEqual(result["score"], 70)
        self.assertIn(
            "Purchasing timeline",
            result["missing_information"]
        )

    def test_location_only(self):
        result = analyze_lead("I am looking in Heidelberg.")

        self.assertEqual(result["location"], "Heidelberg")
        self.assertEqual(result["score"], 30)

    def test_no_information(self):
        result = analyze_lead("Hello, I am interested.")

        self.assertEqual(result["score"], 0)
        self.assertEqual(len(result["missing_information"]), 3)

    def test_empty_inquiry(self):
        result = analyze_lead("")

        self.assertEqual(result["score"], 0)


if __name__ == "__main__":
    unittest.main()