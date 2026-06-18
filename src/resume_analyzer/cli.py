"""Command-line interface for the resume keyword analyzer."""

from __future__ import annotations

import argparse
from pathlib import Path

from resume_analyzer.analyzer import analyze_resume, build_markdown_report


def read_text_file(path: Path) -> str:
    """Read a UTF-8 text file and return its contents."""
    return path.read_text(encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compare a resume against a job description.")
    parser.add_argument("resume", type=Path, help="Path to a resume text file.")
    parser.add_argument("job_description", type=Path, help="Path to a job description text file.")
    parser.add_argument("--output", type=Path, help="Optional path for a Markdown report.")
    parser.add_argument("--limit", type=int, default=25, help="Maximum number of job keywords to analyze.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    resume_text = read_text_file(args.resume)
    job_text = read_text_file(args.job_description)

    result = analyze_resume(resume_text, job_text, keyword_limit=args.limit)
    report = build_markdown_report(result)

    print(f"Resume match score: {result.score:.2f}%")
    print("\nMatched keywords:")
    print("\n".join(f"- {keyword}" for keyword in result.matched_keywords) or "- None")
    print("\nMissing keywords:")
    print("\n".join(f"- {keyword}" for keyword in result.missing_keywords) or "- None")

    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"\nReport saved to {args.output}")


if __name__ == "__main__":
    main()

