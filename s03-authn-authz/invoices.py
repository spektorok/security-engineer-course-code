"""A tiny invoice service for lesson s03. Everyone in it is made up. It listens on this computer only.

    python3 invoices.py             # the version with a hole: it never asks whose invoice it is
    python3 invoices.py --fixed     # the same service with both questions

Two questions, two functions: who_are_you() is authentication, may_you() is authorization."""
import hashlib
import json
import secrets
import sys
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

FIXED = "--fixed" in sys.argv


def digest(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)   # in every Python; scrypt is missing in the one that comes with macOS


def person(role, password):
    salt = secrets.token_bytes(16)
    return {"role": role, "salt": salt, "digest": digest(password, salt)}


USERS = {
    "anna": person("client", "anna-test"),
    "boris": person("client", "boris-test"),
    "olga": person("accountant", "olga-test"),
}
INVOICES = {
    1001: {"id": 1001, "owner": "anna", "sum": 120},
    1002: {"id": 1002, "owner": "boris", "sum": 9400},
}
SESSIONS = {}   # the number in the cookie -> the name of the person


def who_are_you(request):
    """Authentication: the name of the person, or None."""
    cookie = SimpleCookie(request.headers.get("Cookie", ""))
    return SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None


def may_you(user, action, thing=None):
    """Authorization: may this person do this with this thing? Everything that is not listed is refused."""
    role = USERS[user]["role"]
    if action == "read report":
        return role == "accountant"
    if action == "read invoice":
        return role == "accountant" or thing["owner"] == user
    return False


class Service(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_POST(self):
        if self.path != "/login":
            return self.answer(404, "Not Found", {"error": "no such page"})
        form = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        user = USERS.get(form.get("name"))
        given = digest(form.get("password", ""), user["salt"] if user else b"nobody")
        if not user or not secrets.compare_digest(given, user["digest"]):
            return self.answer(401, "Unauthorized", {"error": "wrong name or password"})
        sid = secrets.token_urlsafe(32)
        SESSIONS[sid] = form["name"]
        self.answer(200, "OK", {"hello": form["name"]}, sid)

    def do_GET(self):
        user = who_are_you(self)
        if user is None:
            return self.answer(401, "Unauthorized", {"error": "sign in first"})
        if self.path == "/report":
            if not may_you(user, "read report"):
                return self.answer(403, "Forbidden", {"error": "accountants only"})
            return self.answer(200, "OK", {"total": sum(i["sum"] for i in INVOICES.values())})
        number = self.path.removeprefix("/invoices/")
        invoice = INVOICES.get(int(number)) if number.isdigit() else None
        if invoice is None:
            return self.answer(404, "Not Found", {"error": "no such invoice"})
        if FIXED and not may_you(user, "read invoice", invoice):
            return self.answer(403, "Forbidden", {"error": "not your invoice"})
        self.answer(200, "OK", invoice)

    def answer(self, code, words, body, sid=None):
        data = json.dumps(body).encode() + b"\n"
        self.send_response_only(code, words)
        if code == 401:
            self.send_header("WWW-Authenticate", 'Form realm="invoices"')
        if sid:
            self.send_header("Set-Cookie", f"sid={sid}; HttpOnly; SameSite=Lax; Path=/")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        print(f"{code}  {who_are_you(self) or '-':6} {self.command} {self.path}", flush=True)

    def log_message(self, *a):
        pass


port = 8804 if FIXED else 8803
print(f"http://127.0.0.1:{port}", "with both questions" if FIXED else "with a hole", flush=True)
ThreadingHTTPServer(("127.0.0.1", port), Service).serve_forever()
