"""The invoice service from lessons s20 to s24. Now a separate small service, rights.py, says who may see what.
The four settings of this lesson live in before.py and after.py. Everyone, all the money and all the passwords
are made up. It listens on this computer only."""
import os
import secrets
import traceback
import urllib.parse
import urllib.request
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT, RIGHTS = 8039, "http://127.0.0.1:8139"
INVOICES = {"1001": {"owner": "anna", "sum": 120}, "1002": {"owner": "boris", "sum": 9400},
            "1003": {"owner": "anna"},  # somebody forgot the sum: this one will break the page
            "1004": {"owner": "boris", "sum": 2750}}
DATABASE = "db://invoices:TRAINING-ONLY@10.0.0.5"
SESSIONS = {}  # the number in the cookie -> who it is
HEARD = {"word": ""}  # what the rights service said last, for the journal
DIRECT = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class DoNotKnow(Exception):
    """The rights service gave no answer."""


def ask_rights(user, invoice):
    """Asks the rights service. Returns its word, or raises OSError if there is no answer in one second."""
    HEARD["word"] = "..."
    question = urllib.parse.urlencode({"user": user, "invoice": invoice})
    word = DIRECT.open(f"{RIGHTS}/may?{question}", timeout=1).read(20).decode("utf-8", "replace")
    HEARD["word"] = word or "(empty)"
    return word


def details(error):
    """The error and the places in the code. For the journal this is right, for a stranger it is a map."""
    places = [f"  {os.path.basename(place.filename)}, line {place.lineno}: {place.line}"
              for place in traceback.extract_tb(error.__traceback__)]
    return "\n".join([f"{type(error).__name__}: {error}", *places])


def debug_page(error):
    """What a page for programmers shows: the details and the settings with the password inside."""
    return f"{details(error)}\n  DATABASE = {DATABASE}"


def serve(admin_password, panel_is_for, error_page, may):
    passwords = {"anna": "anna-test", "boris": "boris-test", "olga": "olga-test", "admin": admin_password}

    def show(user, path):
        if path == "/admin":
            if not panel_is_for(user):
                return 403 if user else 401, "the panel is for the admin only"
            return 200, "ADMIN PANEL\nversion 2.1, users: 4, sign-in name: admin\nall invoices: /admin/export"
        if user is None:
            return 401, "sign in first"
        if path == "/admin/export":
            if user != "admin":
                return 403, "the export is for the admin only"
            return 200, "\n".join(f"{n} {i['owner']} {i.get('sum', '?')}" for n, i in INVOICES.items())
        number = path.rpartition("/")[2]
        if number not in INVOICES:
            return 404, "no such invoice"
        if not may(user, number):
            return 403, "this invoice is not yours"
        return 200, f"invoice {number}: {INVOICES[number]['sum']} USD"

    class Service(BaseHTTPRequestHandler):
        def do_POST(self):
            form = dict(urllib.parse.parse_qsl(self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()))
            name = form.get("name")
            if name not in passwords or not secrets.compare_digest(form.get("password", ""), passwords[name]):
                return self.answer(name, 401, "wrong name or password")
            sid = secrets.token_urlsafe(32)
            SESSIONS[sid] = name
            self.answer(name, 200, "signed in", f"sid={sid}; HttpOnly; SameSite=Lax; Path=/")

        def do_GET(self):
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            user = SESSIONS.get(cookie["sid"].value) if "sid" in cookie else None
            try:
                code, text = show(user, self.path)
            except DoNotKnow:
                code, text = 503, "cannot check your rights now, try again later"
                print("ALARM  the rights service does not answer", flush=True)
            except Exception as error:
                number = "E-" + secrets.token_hex(2).upper()
                code, text = 500, error_page(error, number)
                print(f"{number}  {details(error)}", flush=True)
            self.answer(user, code, text)

        def answer(self, user, code, text, cookie=None):
            if self.path.startswith("/invoices/") and user:
                print(f"{user}  {self.path.rpartition('/')[2]}: {HEARD['word']} -> {code}", flush=True)
            else:
                print(f"{code}  {user or 'nobody'}  {self.path}", flush=True)
            self.send_response(code)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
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
