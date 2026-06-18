"""Core resume analysis logic."""

from __future__ import annotations

from dataclasses import dataclass

from resume_analyzer.text_processing import extract_keywords, normalize_text


@dataclass(frozen=True)
class AnalysisResult:
    """Keyword comparison result."""

    score: float
    matched_keywords: list[str]
    missing_keywords: list[str]
    job_keywords: list[str]


def analyze_resume(resume_text: str, job_description: str, keyword_limit: int = 25) -> AnalysisResult:
    """Compare resume text with a job description."""
    job_keywords = extract_keywords(job_description, limit=keyword_limit)
    resume_normalized = normalize_text(resume_text)

    matched = [keyword for keyword in job_keywords if keyword in resume_normalized]
    missing = [keyword for keyword in job_keywords if keyword not in resume_normalized]
    score = (len(matched) / len(job_keywords) * 100) if job_keywords else 0.0

    return AnalysisResult(
        score=round(score, 2),
        matched_keywords=matched,
        missing_keywords=missing,
        job_keywords=job_keywords,
    )


def build_markdown_report(result: AnalysisResult) -> str:
    """Create a human-readable Markdown report."""
    matched = "\n".join(f"- {keyword}" for keyword in result.matched_keywords) or "- None"
    missing = "\n".join(f"- {keyword}" for keyword in result.missing_keywords) or "- None"

    suggestions = "\n".join(
        f"- Add evidence of `{keyword}` if it matches your real experience."
        for keyword in result.missing_keywords[:8]
    ) or "- Your resume already covers the main job keywords."

    return f"""# Resume Keyword Report

## Match Score

{result.score:.2f}%

## Matched Keywords

{matched}

## Missing Keywords

{missing}

## Suggestions

{suggestions}
"""

