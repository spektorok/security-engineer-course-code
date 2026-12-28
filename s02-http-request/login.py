"""The sign-in page of the teapot shop for lesson s02. Everyone in it is made up. It listens on this computer only.

    python3 login.py             # port 8802: the cookie holds the NAME of the person
    python3 login.py --fixed     # port 8812: the cookie holds a random number, the name stays on the server

The window with the server shows every request exactly as it arrived, line by line.
Only the password is replaced with stars: a password must never get into a log."""
import hashlib
import re
import secrets
import sys
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

FIXED = "--fixed" in sys.argv


def digest(password, salt):                       # how to store passwords is lesson s04
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000)


def person(password, invoice, total):
    salt = secrets.token_bytes(16)
    return {"salt": salt, "digest": digest(password, salt), "invoice": invoice, "sum": total}


USERS = {"anna": person("anna-test", 1001, 120), "boris": person("boris-test", 1002, 9400)}
SESSIONS = {}                                     # random number -> name, only the fixed version uses it

FORM = """<!doctype html><title>Sign in</title>
<form method="post" action="/login">
<input name="login" placeholder="login"> <input name="password" type="password" placeholder="password">
<button>Sign in</button></form>
"""


def password_is_right(name, password):
    user = USERS.get(name)
    given = digest(password, user["salt"] if user else b"nobody")
    return bool(user) and secrets.compare_digest(given, user["digest"])


class Site(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def visitor(self):
        """Whose cookie is this? The name of the person, or None."""
        cookie = SimpleCookie(self.headers.get("Cookie", ""))
        if FIXED:
            return SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None
        name = cookie["user"].value if "user" in cookie else None
        return name if name in USERS else None    # the hole: we believe whatever the browser wrote

    def do_GET(self):
        self.show()
        page = self.path.split("?")[0]
        if page == "/":
            return self.answer(200, "OK", FORM)
        if page == "/account":
            name = self.visitor()
            if name is None:
                return self.answer(303, "See Other", "", {"Location": "/"})
            user = USERS[name]
            return self.answer(200, "OK", f"<h1>Hello, {name}</h1><p>Invoice {user['invoice']}, sum {user['sum']}</p>\n")
        if page == "/broken":
            try:
                raise RuntimeError("no connection to the database")
            except RuntimeError as error:         # the reason goes to our log, the visitor gets a plain sentence
                print(f"   !! {error}", flush=True)
                return self.answer(500, "Internal Server Error", "<h1>Something broke on our side</h1>\n")
        self.answer(404, "Not Found", "<h1>No such page</h1>\n")

    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()
        self.show(body)
        if self.path != "/login":
            return self.answer(404, "Not Found", "<h1>No such page</h1>\n")
        form = {key: values[0] for key, values in parse_qs(body).items()}
        name = form.get("login", "")
        if not password_is_right(name, form.get("password", "")):
            return self.answer(303, "See Other", "", {"Location": "/?wrong"})
        if FIXED:
            sid = secrets.token_urlsafe(32)       # 32 random bytes: nobody can guess this
            SESSIONS[sid] = name
            cookie = f"sid={sid}; Path=/; Secure; HttpOnly; SameSite=Lax"
        else:
            cookie = f"user={name}; Path=/"
        self.answer(303, "See Other", "", {"Location": "/account", "Set-Cookie": cookie})

    def show(self, body=""):
        """Print the request as it came."""
        print("\n" + self.requestline, flush=True)
        for key, value in self.headers.items():
            print(f"{key}: {value}", flush=True)
        if body:
            print("\n" + re.sub(r"(password=)[^&]*", r"\1***", body), flush=True)

    def answer(self, code, words, body, headers=None):
        data = body.encode()
        self.send_response_only(code, words)
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        if data:
            self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        print(f"   -> {code} {words}", flush=True)

    def log_message(self, *a):
        pass


port = 8812 if FIXED else 8802
print(f"http://127.0.0.1:{port}", "random number in the cookie" if FIXED else "name in the cookie", flush=True)
ThreadingHTTPServer(("127.0.0.1", port), Site).serve_forever()
