"""The invoice service from lesson s20. Now it has pages, so people open it in a browser.
People, sign-in and cookies live here; the pages are in before.py, words.py and after.py.
The database is left out to keep the code short. Everyone is made up.
It listens on this computer only. Add --csp and the page allows only code from its own files."""
import secrets
import sys
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, urlsplit

PORT = 8021
PEOPLE = {"anna": "client", "boris": "client", "olga": "accountant"}  # the password is the name and -test
INVOICES = {
    1001: {"owner": "anna", "sum": 120, "note": "paper for O'Neil"},
    1002: {"owner": "boris", "sum": 9400, "note": "server for the office"},
}
SESSIONS = {}  # the number in the cookie -> the name of the person

SIGN_IN = """<form method="post" action="/login"><input name="name" placeholder="anna">
<input name="password" type="password" placeholder="anna-test"><button>Sign in</button></form>"""
NOTE_FORM = """<form method="post" action="/note"><textarea name="note" rows="3" cols="60"></textarea>
<button>Save the note</button></form>"""


def rows_for(user):
    """An accountant sees every invoice, a client sees only their own."""
    return [(n, one) for n, one in INVOICES.items() if PEOPLE[user] == "accountant" or one["owner"] == user]


def frame(user, search, rows, note_html):
    """The whole page: the search field, the invoices and, for a client, a field for the note."""
    lines = "".join(f"<li>{n}, {one['owner']}, {one['sum']} USD. Note: {note_html(one['note'])}</li>" for n, one in rows)
    return f"""<!doctype html><meta charset="utf-8"><title>Invoices</title>
<style>body{{font:20px system-ui;margin:2em}} li{{margin:.6em 0}}</style>
<h1>Invoices</h1><p>You are {user}, {PEOPLE[user]}. <a href="/">all</a></p>
{search}<ul>{lines}</ul>{NOTE_FORM if PEOPLE[user] == "client" else ""}
<p id="tab"></p><script src="/page.js"></script>"""


def serve(note_html, search_html, script):
    """note_html(note) and search_html(text) turn the words of people into a page, script is our own code for it."""

    class Service(BaseHTTPRequestHandler):
        def form(self):
            return dict(parse_qsl(self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()))

        def user(self):
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            return SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None

        def do_POST(self):
            form, user = self.form(), self.user()
            if self.path == "/login" and form.get("name") in PEOPLE and form.get("password") == form["name"] + "-test":
                sid = secrets.token_urlsafe(32)
                SESSIONS[sid] = form["name"]
                return self.answer(303, "", go="/", cookie=f"sid={sid}; HttpOnly; SameSite=Lax; Path=/")
            if self.path == "/note" and user:
                for number, one in INVOICES.items():
                    if one["owner"] == user:
                        one["note"] = form.get("note", "")
                return self.answer(303, "", go="/")
            self.answer(401, "wrong name or password")

        def do_GET(self):
            user, address = self.user(), urlsplit(self.path)
            asked = dict(parse_qsl(address.query))
            if address.path == "/page.js":
                return self.answer(200, script, kind="text/javascript")
            if user is None:
                return self.answer(401, SIGN_IN)
            if address.path == "/report":
                if PEOPLE[user] != "accountant":
                    return self.answer(403, "this report is not for you", kind="text/plain")
                return self.answer(200, f"report: {sum(one['sum'] for one in INVOICES.values())} USD", kind="text/plain")
            text = asked.get("text", "")  # empty on the first page
            rows = [row for row in rows_for(user) if text in row[1]["note"]]
            self.answer(200, frame(user, search_html(text), rows, note_html))

        def answer(self, code, text, kind="text/html", go=None, cookie=None):
            if self.path == "/report":
                print(f"{code}  {self.user() or 'nobody'}  /report", flush=True)
            self.send_response(code)
            self.send_header("Content-Type", kind + "; charset=utf-8")
            if "--csp" in sys.argv:
                self.send_header("Content-Security-Policy", "script-src 'self'")
            if go:
                self.send_header("Location", go)
            if cookie:
                self.send_header("Set-Cookie", cookie)
            self.end_headers()
            self.wfile.write(text.encode())

        def log_message(self, *args):
            pass

    print(f"http://127.0.0.1:{PORT}", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Service).serve_forever()
    except KeyboardInterrupt:
        pass
