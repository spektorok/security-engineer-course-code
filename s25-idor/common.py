"""The invoice service from lesson s03, one version later. Everyone in it is made up.
People, login, cookie and the rule live here; the doors are in before.py and after.py.
It listens on this computer only. Add --random to give invoices long random numbers."""
import hashlib
import json
import secrets
import sys
import uuid
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 8025


def digest(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)  # as in s03: works in the Python of macOS too


def person(number, role, password):
    salt = secrets.token_bytes(16)
    return {"id": number, "role": role, "salt": salt, "digest": digest(password, salt)}


USERS = {
    "anna": person(501, "client", "anna-test"),
    "boris": person(502, "client", "boris-test"),
    "olga": person(900, "accountant", "olga-test"),
}
INVOICES = {
    "1001": {"id": "1001", "owner": "anna", "sum": 120, "address": "Test street 1, apt 5"},
    "1002": {"id": "1002", "owner": "boris", "sum": 9400, "address": "Test street 9, apt 12"},
}
SESSIONS = {}  # the number in the cookie -> the name of the person

if "--random" in sys.argv:
    INVOICES = {str(uuid.uuid4()): invoice for invoice in INVOICES.values()}
    for number, invoice in INVOICES.items():
        invoice["id"] = number
        print("invoice of", invoice["owner"], number, flush=True)


def short(invoice):
    """What the page shows. The file has more: it also carries the home address."""
    return {key: invoice[key] for key in ("id", "owner", "sum")}


def may_you(user, action, invoice):
    """Authorization, the same rule as in s03. Everything that is not listed is refused."""
    if action == "read":
        return invoice["owner"] == user or USERS[user]["role"] == "accountant"
    if action == "send":
        return invoice["owner"] == user
    return False


def serve(handle):
    """handle(user, method, path, body) returns (code, dict or text)."""

    class Service(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def user(self):
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            return SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None

        def body(self):
            return json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")

        def do_POST(self):
            if self.path == "/login":
                return self.login(self.body())
            self.route()

        def do_GET(self):
            self.route()

        def do_DELETE(self):
            self.route()

        def login(self, form):
            user = USERS.get(form.get("name"))
            given = digest(form.get("password", ""), user["salt"] if user else b"nobody")
            if not user or not secrets.compare_digest(given, user["digest"]):
                return self.answer(401, {"error": "wrong name or password"})
            sid = secrets.token_urlsafe(32)
            SESSIONS[sid] = form["name"]
            self.answer(200, {"hello": form["name"]}, sid)

        def route(self):
            user = self.user()
            if user is None:
                return self.answer(401, {"error": "sign in first"})
            self.answer(*handle(user, self.command, self.path, self.body()))

        def answer(self, code, data, sid=None):
            self.close_connection = True  # one question, one answer: no extra headers on the screen, as in s03
            self.send_response_only(code)
            if sid:
                self.send_header("Set-Cookie", f"sid={sid}; HttpOnly; SameSite=Lax; Path=/")
            self.end_headers()
            self.wfile.write(((data if isinstance(data, str) else json.dumps(data)) + "\n").encode())
            print(f"{code}  {self.user() or '-':6} {self.command} {self.path}", flush=True)

        def log_message(self, *args):
            pass

    print(f"http://127.0.0.1:{PORT}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Service).serve_forever()
