"""The invoice service from lessons s03 and s25. Now the invoices live in a database.
People, login and the database live here; the search is in before.py, quotes.py and after.py.
Everyone is made up. It listens on this computer only.
Add --small-rights and the search will not be allowed to read the table of users."""
import hashlib
import json
import secrets
import sqlite3
import sys
import threading
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, urlsplit

PORT = 8020
SESSIONS = {}  # the number in the cookie -> the name of the person
LOCK = threading.Lock()


def digest(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600_000).hex()


PLACE = "file:invoices?mode=memory&cache=shared"  # the database lives in memory, nothing is written to disk
db = sqlite3.connect(PLACE, uri=True, check_same_thread=False)
db.execute("CREATE TABLE users (name TEXT, role TEXT, salt BLOB, digest TEXT)")
db.execute("CREATE TABLE invoices (id INTEGER, owner TEXT, sum INTEGER, note TEXT)")
for name, role in (("anna", "client"), ("boris", "client"), ("olga", "accountant")):
    salt = secrets.token_bytes(16)
    db.execute("INSERT INTO users VALUES (?, ?, ?, ?)", (name, role, salt, digest(name + "-test", salt)))
db.execute("INSERT INTO invoices VALUES (1001, 'anna', 120, 'paper for O''Neil')")
db.execute("INSERT INTO invoices VALUES (1002, 'boris', 9400, 'server for the office')")
db.commit()

search_db = sqlite3.connect(PLACE, uri=True, check_same_thread=False)  # the search has its own way into the database
if "--small-rights" in sys.argv:
    search_db.set_authorizer(
        lambda action, table, *rest: sqlite3.SQLITE_DENY if action == sqlite3.SQLITE_READ and table == "users" else sqlite3.SQLITE_OK
    )


def ask_db(sql, values=()):
    """Shows what the database receives, then asks it."""
    print("SQL   ", sql, flush=True)
    if values:
        print("VALUES", values, flush=True)
    with LOCK:
        return [{"id": row[0], "owner": row[1], "sum": row[2]} for row in search_db.execute(sql, values)]


def one_user(name):
    with LOCK:
        return db.execute("SELECT role, salt, digest FROM users WHERE name = ?", (name,)).fetchone()


def role(name):
    return one_user(name)[0]


def serve(handle):
    """handle(user, path, asked) returns (code, dict or list)."""

    class Service(BaseHTTPRequestHandler):
        def user(self):
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            return SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None

        def do_POST(self):
            form = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
            user = one_user(form.get("name"))
            given = digest(form.get("password", ""), user[1] if user else b"nobody")
            if self.path != "/login" or not user or not secrets.compare_digest(given, user[2]):
                return self.answer(401, {"error": "wrong name or password"})
            sid = secrets.token_urlsafe(32)
            SESSIONS[sid] = form["name"]
            self.answer(200, {"hello": form["name"]}, sid)

        def do_GET(self):
            user = self.user()
            if user is None:
                return self.answer(401, {"error": "sign in first"})
            address = urlsplit(self.path)
            try:
                code, data = handle(user, address.path, dict(parse_qsl(address.query)))
            except sqlite3.Error as error:
                print("DATABASE ERROR", error, flush=True)      # only our own log knows the details
                code, data = 500, {"error": "something broke"}
            self.answer(code, data)

        def answer(self, code, data, sid=None):
            self.send_response(code)
            if sid:
                self.send_header("Set-Cookie", f"sid={sid}; HttpOnly; SameSite=Lax; Path=/")
            self.end_headers()
            self.wfile.write((json.dumps(data) + "\n").encode())

        def log_message(self, *args):
            pass

    print(f"http://127.0.0.1:{PORT}", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Service).serve_forever()
    except KeyboardInterrupt:
        pass
