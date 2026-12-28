"""The invoice service of the course plus one new button: Pay. Everyone in it is made up. It listens on this computer only."""
import hashlib
import json
import os
import pathlib
import secrets
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", 8031))
WORK = pathlib.Path(os.environ.get("WORK", "work"))   # orders and the journal live here, the service creates it


def digest(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)


def person(role, password):
    salt = secrets.token_bytes(16)
    return {"role": role, "salt": salt, "digest": digest(password, salt)}


USERS = {
    "anna": person("client", "anna-test"),
    "boris": person("client", "boris-test"),
    "olga": person("accountant", "olga-test"),
}
INVOICES = {
    "1001": {"id": "1001", "owner": "anna", "sum": 120, "status": "waiting", "shipped": 0},
    "1002": {"id": "1002", "owner": "boris", "sum": 9400, "status": "waiting", "shipped": 0},
}
SESSIONS = {}


def journal(who, what):
    with open(WORK / "journal.log", "a") as file:
        file.write(f"{who} {what}\n")


def serve(handle):
    """handle(request) returns (code, dict). request has: user, method, path, raw, body, headers."""
    WORK.mkdir(exist_ok=True)
    for old in WORK.glob("*"):
        old.unlink()

    class Service(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def do_GET(self):
            self.route()

        def do_POST(self):
            self.route()

        def route(self):
            self.method = self.command
            self.raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            try:
                self.body = json.loads(self.raw or b"{}")
            except ValueError:
                return self.answer(400, {"error": "send JSON"})
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            self.user = SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None
            if self.path == "/login":
                return self.login()
            if self.user is None and self.path != "/paid":   # the payment company has no cookie
                return self.answer(401, {"error": "sign in first"})
            self.answer(*handle(self))

        def login(self):
            user = USERS.get(self.body.get("name"))
            given = digest(self.body.get("password", ""), user["salt"] if user else b"nobody")
            if not user or not secrets.compare_digest(given, user["digest"]):
                return self.answer(401, {"error": "wrong name or password"})
            sid = secrets.token_urlsafe(32)
            SESSIONS[sid] = self.body["name"]
            self.answer(200, {"hello": self.body["name"]}, sid)

        def answer(self, code, data, sid=None):
            self.close_connection = True   # one question, one answer: no extra headers on the screen, as in s03
            self.send_response_only(code)
            if sid:
                self.send_header("Set-Cookie", f"sid={sid}; HttpOnly; SameSite=Lax; Path=/")
            self.end_headers()
            self.wfile.write((json.dumps(data) + "\n").encode())

        def log_message(self, *args):
            pass

    print(f"http://127.0.0.1:{PORT}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Service).serve_forever()
