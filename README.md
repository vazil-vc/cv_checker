# Resume Keyword Analyzer

A Python web project that compares a resume against a job description and produces a match score, missing keywords, and improvement suggestions.

This is designed as a CV-friendly project: it has a clear problem, a browser frontend, a Python backend, a command-line interface, tests, sample data, and no heavy dependencies.

## Features

- Calculates keyword match score between a resume and a job description
- Extracts important keywords using frequency-based text analysis
- Shows matched and missing skills or terms
- Generates a readable Markdown report
- Includes a clean browser-based frontend
- Includes unit tests and sample input files

## Project Structure

```text
resume-keyword-analyzer/
|-- data/
|   |-- sample_job_description.txt
|   `-- sample_resume.txt
|-- src/
|   `-- resume_analyzer/
|       |-- __init__.py
|       |-- analyzer.py
|       |-- cli.py
|       |-- text_processing.py
|       `-- web.py
|-- tests/
|   `-- test_analyzer.py
|-- web/
|   |-- app.js
|   |-- index.html
|   `-- styles.css
|-- .gitignore
|-- pyproject.toml
`-- README.md
```

## Quick Start

Install the project:

```bash
python -m pip install -e .
```

Start the web app:

```bash
python -m resume_analyzer.web
```

Open this URL in your browser:

```text
http://127.0.0.1:8000
```

## Command Line Usage

Run the sample analysis:

```bash
python -m resume_analyzer.cli data/sample_resume.txt data/sample_job_description.txt
```

Save a report:

```bash
python -m resume_analyzer.cli data/sample_resume.txt data/sample_job_description.txt --output report.md
```

Or use the installed shortcut:

```bash
resume-analyzer data/sample_resume.txt data/sample_job_description.txt --output report.md
```

## Run Tests

```bash
python -m unittest
```

## Example Output

```text
Resume match score: 72.73%

Matched keywords:
- python
- sql
- dashboard

Missing keywords:
- machine learning
- api
- deployment
```

## CV Description

Resume Keyword Analyzer | Python, HTML, CSS, JavaScript

Built a web-based resume analyzer with a Python backend and browser frontend. The app compares resumes with job descriptions, extracts relevant keywords, calculates a match score, and highlights missing skills. Implemented modular text processing, a command-line interface, test coverage, and packaging for easy installation.
