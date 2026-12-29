import json
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from btp.storage import list_alerts

PAGE = Path(__file__).with_name("dashboard.html")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        kind = "application/json"
        if self.path == "/":
            kind = "text/html; charset=utf-8"
            body = PAGE.read_bytes()
        elif self.path == "/api/alerts":
            body = json.dumps(list_alerts()).encode()
        elif self.path == "/api/stats":
            alerts = list_alerts()
            stats = {"total": len(alerts),
                     "severity": Counter(a["severity"] for a in alerts)}
            body = json.dumps(stats).encode()
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Dashboard: http://127.0.0.1:8000")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()


if __name__ == "__main__":
    import os
    host = os.getenv("API_HOST", "127.0.0.1")
    print("Dashboard: http://127.0.0.1:8000")
    ThreadingHTTPServer((host, 8000), Handler).serve_forever()
