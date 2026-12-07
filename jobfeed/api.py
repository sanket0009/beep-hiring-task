"""Small standard-library HTTP API for the job feed.

Run with ``python -m jobfeed.api`` and request ``GET /jobs?city=Pune&q=analyst``.
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from .feed import load, search


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


class JobsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        request = urlsplit(self.path)
        if request.path != "/jobs":
            self.send_error(404, "Not found")
            return

        params = parse_qs(request.query)
        city = params.get("city", [None])[0]
        role = params.get("q", [None])[0]
        fresher_param = params.get("fresher_only", ["true"])[0].casefold()
        fresher_only = fresher_param not in ("0", "false", "no")

        try:
            jobs = search(load(DATA_PATH), city=city, role_contains=role,
                          fresher_only=fresher_only)
            body = json.dumps(jobs, ensure_ascii=False).encode("utf-8")
        except (OSError, json.JSONDecodeError) as exc:
            self.send_error(500, f"Could not load job data: {exc}")
            return

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    server = ThreadingHTTPServer(("0.0.0.0", 8000), JobsHandler)
    print("Serving job feed on http://localhost:8000/jobs")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
