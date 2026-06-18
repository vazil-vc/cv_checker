"""Small web app for the resume keyword analyzer."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from resume_analyzer.analyzer import analyze_resume


PROJECT_ROOT = Path(__file__).resolve().parents[2]
WEB_ROOT = PROJECT_ROOT / "web"


class ResumeAnalyzerHandler(BaseHTTPRequestHandler):
    """Serve the frontend and analysis API."""

    def do_GET(self) -> None:
        routes = {
            "/": WEB_ROOT / "index.html",
            "/app.js": WEB_ROOT / "app.js",
            "/styles.css": WEB_ROOT / "styles.css",
        }
        path = urlparse(self.path).path
        file_path = routes.get(path)

        if file_path is None:
            self.send_error(404, "Page not found")
            return

        self._send_file(file_path)

    def do_POST(self) -> None:
        if urlparse(self.path).path != "/api/analyze":
            self.send_error(404, "API route not found")
            return

        content_length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(content_length).decode("utf-8")

        try:
            payload = json.loads(raw_body)
            resume = payload.get("resume", "")
            job_description = payload.get("jobDescription", "")
            result = analyze_resume(resume, job_description)
        except json.JSONDecodeError:
            self._send_json({"error": "Invalid request body"}, status=400)
            return

        self._send_json(
            {
                "score": result.score,
                "matchedKeywords": result.matched_keywords,
                "missingKeywords": result.missing_keywords,
                "jobKeywords": result.job_keywords,
            }
        )

    def log_message(self, format: str, *args: object) -> None:
        """Keep the terminal output quiet unless there is an error."""

    def _send_file(self, file_path: Path) -> None:
        if not file_path.exists():
            self.send_error(404, "File not found")
            return

        content_types = {
            ".html": "text/html; charset=utf-8",
            ".css": "text/css; charset=utf-8",
            ".js": "application/javascript; charset=utf-8",
        }
        body = file_path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_types.get(file_path.suffix, "text/plain"))
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, data: dict[str, object], status: int = 200) -> None:
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", 8000), ResumeAnalyzerHandler)
    print("Resume Keyword Analyzer is running at http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server.")
    server.serve_forever()


if __name__ == "__main__":
    main()

