"""The invoice service with the code of one pull request inside.
  python3 server.py pr/1.py
Only this computer, http://127.0.0.1:8028. People and sums are invented."""
import importlib.util
import sqlite3
import sys
import traceback
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qsl, urlsplit

PORT = 8028
SESSIONS = {"test-anna": "anna", "test-boris": "boris"}  # ready sessions, so the demo stays short

DB = sqlite3.connect(":memory:")
DB.execute("CREATE TABLE invoices (id, owner, title, sum)")
DB.executemany(
    "INSERT INTO invoices VALUES (?, ?, ?, ?)",
    [(1001, "anna", "hosting May", 120), (1002, "boris", "hosting June", 9400)],
)


def load(path):
    spec = importlib.util.spec_from_file_location("pull_request", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # from here on the code of the pull request is running
    return module


class Service(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        cookie = SimpleCookie(self.headers.get("Cookie", ""))
        user = SESSIONS.get(cookie["session"].value) if "session" in cookie else None
        if user is None:
            return self.answer(401, "sign in first")
        if url.path != "/search":
            return self.answer(404, "no such page")
        try:
            rows = PR.search(DB, user, dict(parse_qsl(url.query)))
            self.answer(200, "\n".join(f"{n} {owner} {title}: {total}" for n, owner, title, total in rows) or "nothing found")
        except Exception:
            self.answer(500, traceback.format_exc())  # debug page: handy for us and for a thief

    def answer(self, code, text):
        self.send_response(code)
        self.end_headers()
        self.wfile.write((text.rstrip() + "\n").encode())

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    PR = load(sys.argv[1])
    if "--quiet" not in sys.argv:
        print(f"service with {sys.argv[1]}: http://127.0.0.1:{PORT}", flush=True)
    HTTPServer(("127.0.0.1", PORT), Service).serve_forever()
