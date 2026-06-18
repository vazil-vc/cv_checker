import unittest

from resume_analyzer.analyzer import analyze_resume, build_markdown_report


class AnalyzeResumeTests(unittest.TestCase):
    def test_score_counts_matched_keywords(self):
        resume = "Python developer with SQL and dashboard experience."
        job = "We need Python, SQL, machine learning, and dashboard skills."

        result = analyze_resume(resume, job, keyword_limit=4)

        self.assertGreater(result.score, 0)
        self.assertIn("python", result.matched_keywords)
        self.assertIn("machine learning", result.missing_keywords)

    def test_report_contains_sections(self):
        result = analyze_resume("Python and SQL", "Python SQL API", keyword_limit=3)

        report = build_markdown_report(result)

        self.assertIn("# Resume Keyword Report", report)
        self.assertIn("## Match Score", report)
        self.assertIn("## Suggestions", report)


if __name__ == "__main__":
    unittest.main()

