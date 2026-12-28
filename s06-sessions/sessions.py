"""The invoice service from lesson s03, now about the life of one session. Everyone in it is made up.
It listens on this computer only.

    python3 sessions.py             # port 8841: "Sign out" happens in the browser only, a session lives forever
    python3 sessions.py --fixed     # port 8842: the server forgets the number, and time runs out on its own

The times are short so that you can watch them: 10 and 30 seconds. A real service has minutes and hours."""
import hashlib
import json
import secrets
import sys
import time
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

FIXED = "--fixed" in sys.argv
IDLE = 10                                         # seconds without a single request
FULL = 30                                         # seconds since the sign-in, whatever happens


def digest(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)


def person(password):
    salt = secrets.token_bytes(16)
    return {"salt": salt, "digest": digest(password, salt)}


USERS = {"anna": person("anna-test"), "boris": person("boris-test")}
INVOICES = {
    "1001": {"id": 1001, "owner": "anna", "sum": 120},
    "1002": {"id": 1002, "owner": "boris", "sum": 9400},
}
SESSIONS = {}   # the number in the cookie -> who, from which program, when signed in, when last seen


def number(request):
    cookie = SimpleCookie(request.headers.get("Cookie", ""))
    return cookie["sid"].value if "sid" in cookie else None


def who_are_you(request):
    """The name of the person, or None. In the fixed version an old session is erased right here."""
    session = SESSIONS.get(number(request))
    if session is None:
        return None
    now = time.monotonic()
    if FIXED:
        if now - session["seen"] > IDLE or now - session["born"] > FULL:
            del SESSIONS[number(request)]
            return None
    session["seen"] = now
    return session["name"]


class Service(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path == "/login":
            return self.login(json.loads(body or b"{}"))
        user = who_are_you(self)
        if user is None:
            return self.answer(401, "Unauthorized", {"error": "sign in first"})
        if self.path == "/logout":
            if FIXED:
                SESSIONS.pop(number(self), None)
            return self.answer(200, "OK", {"bye": user}, "sid=; Max-Age=0; Path=/")
        if self.path == "/logout-everywhere":
            for sid in [s for s, one in SESSIONS.items() if one["name"] == user]:
                del SESSIONS[sid]
            return self.answer(200, "OK", {"bye": user, "devices": "all"}, "sid=; Max-Age=0; Path=/")
        self.answer(404, "Not Found", {"error": "no such page"})

    def login(self, form):
        user = USERS.get(form.get("name"))
        given = digest(form.get("password", ""), user["salt"] if user else b"nobody")
        if not user or not secrets.compare_digest(given, user["digest"]):
            return self.answer(401, "Unauthorized", {"error": "wrong name or password"})
        sid, now = secrets.token_urlsafe(32), time.monotonic()
        SESSIONS[sid] = {"name": form["name"], "from": self.headers.get("User-Agent", "?"), "born": now, "seen": now}
        self.answer(200, "OK", {"hello": form["name"]}, f"sid={sid}; HttpOnly; Secure; SameSite=Lax; Path=/")

    def do_GET(self):
        user = who_are_you(self)
        if user is None:
            return self.answer(401, "Unauthorized", {"error": "sign in first"})
        if self.path == "/sessions":
            return self.answer(200, "OK", {"open": [s["from"] for s in SESSIONS.values() if s["name"] == user]})
        invoice = INVOICES.get(self.path.rpartition("/")[2])
        if invoice is None:
            return self.answer(404, "Not Found", {"error": "no such invoice"})
        if invoice["owner"] != user:
            return self.answer(403, "Forbidden", {"error": "not your invoice"})
        self.answer(200, "OK", invoice)

    def answer(self, code, words, body, cookie=None):
        data = json.dumps(body).encode() + b"\n"
        self.send_response_only(code, words)
        if code == 401:
            self.send_header("WWW-Authenticate", 'Form realm="invoices"')
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        print(f"{code}  {self.command} {self.path}   open sessions: {len(SESSIONS)}", flush=True)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    port = 8842 if FIXED else 8841
    print(f"http://127.0.0.1:{port}", f"idle {IDLE} s, full {FULL} s" if FIXED else "sessions never end", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", port), Service).serve_forever()
    except KeyboardInterrupt:
        pass
