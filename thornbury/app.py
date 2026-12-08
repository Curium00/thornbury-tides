"""Thornbury Harbour tide tables as a small JSON web service."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from .tides import tides_for


def route(path, query):
    """(status, body) for a request. Kept apart from HTTP so the tests can call it directly."""
    if path == "/health":
        return 200, {"status": "ok"}
    if path == "/tides":
        day = query.get("date", [""])[0]
        times = tides_for(day)
        if times is None:
            return 404, {"error": f"no tide table for {day!r}"}
        return 200, {"date": day, "tides": times}
    if path == "/version":
        return 200, {"commit": os.environ.get("GIT_COMMIT", "dev"), "banner": os.environ.get("SITE_BANNER", "local")}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        status, body = route(url.path, parse_qs(url.query))
        data = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        pass


def main():
    port = int(os.environ.get("PORT", "8080"))
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
